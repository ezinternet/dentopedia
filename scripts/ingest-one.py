#!/usr/bin/env python3
"""
ingest-one.py — One-paper-at-a-time sequential ingest helper

Sequential loop:
  1.  python3 scripts/ingest-one.py --next
      Prints next pending stem + extracted PDF text (up to 40 000 chars).
      Claude reads output, then writes sources/{stem}.md, wiki/{category}/{stem}.md, index.md.

  2.  python3 scripts/ingest-one.py --finish <stem>
      - Compares the pages with the original (scripts/source-fidelity-check.py --new); stops on errors
      - Per-file git commits  (sources/{stem}.md, wiki/{category}/{stem}.md, index.md)
      - Refreshes the category landing page(s) the new wiki page landed in
      - git push origin main
      - qmd update && qmd embed
      - Marks stem as processed in .ingest-queue

  3.  Repeat until `--next` prints "Queue is empty."
"""

import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
PAPERS = REPO / "papers"
SOURCES = REPO / "sources"
WIKI = REPO / "wiki"
PAPERS = REPO / "papers"
QUEUE_FILE = REPO / ".ingest-queue"
INDEX = REPO / "index.md"

MAX_CHARS = 40_000  # 12k에서 상향 (2026-12-04): 12k로는 umbrella review 본문 Results(~22.6k자 지점)가 잘림
MAX_PAGES = 15


# ── queue helpers ────────────────────────────────────────────────────────────

def load_queue():
    if not QUEUE_FILE.exists():
        return {"pending": [], "processed": []}
    return json.loads(QUEUE_FILE.read_text())


def save_queue(q):
    QUEUE_FILE.write_text(json.dumps(q, indent=2, ensure_ascii=False))


# ── PDF extraction ───────────────────────────────────────────────────────────

def extract_text(pdf_path: Path) -> str:
    try:
        import pypdf
    except ImportError:
        sys.exit("pypdf not installed: pip install pypdf")

    reader = pypdf.PdfReader(str(pdf_path))
    text = ""
    for page in reader.pages[:MAX_PAGES]:
        t = page.extract_text()
        if t:
            text += t + "\n"
        if len(text) > MAX_CHARS:
            break
    return text[:MAX_CHARS]


# ── git helpers ───────────────────────────────────────────────────────────────

def git(args, cwd=REPO):
    result = subprocess.run(
        ["git"] + args, cwd=str(cwd), capture_output=True, text=True
    )
    return result.returncode, result.stdout.strip(), result.stderr.strip()


def commit_file(rel_path: str, message: str):
    rc, _, err = git(["add", rel_path])
    if rc != 0:
        print(f"  [warn] git add {rel_path}: {err}")
        return
    # 트레일러는 실제로 작업한 모델을 적어야 한다. 스크립트는 모델을 알 수 없으므로
    # 호출 측이 INGEST_COAUTHOR로 지정한다 (예: "Claude Haiku 5.5 <noreply@anthropic.com>").
    coauthor = os.environ.get("INGEST_COAUTHOR", "Claude <noreply@anthropic.com>")
    # pathspec(`-- rel_path`)은 필수다. 없으면 인덱스에 스테이징된 무관한 파일까지
    # 함께 커밋되고 push되어, 공개 리포에 의도치 않은 내용이 영구히 남는다.
    rc, out, err = git(
        ["commit", "-m", message + f"\n\nCo-Authored-By: {coauthor}", "--", rel_path]
    )
    if rc != 0 and "nothing to commit" not in err and "nothing to commit" not in out:
        print(f"  [warn] git commit {rel_path}: {err or out}")
    else:
        print(f"  ✓ committed: {rel_path}")


# ── category landing refresh ─────────────────────────────────────────────────

def refresh_landing_pages(wiki_files) -> list[Path]:
    """Regenerate the landing page of every folder that just received a wiki page.

    Returns the landing paths whose content actually changed.

    Why this runs at ingest: a landing page's `## Papers in this Category` table
    is a static snapshot written once by gen-category-landing.py. Nothing else
    regenerates it, so each ingest silently widened the gap between a folder's
    table and its real contents. Measured 2026-08-29 before this hook existed:
    35 of 121 landing pages had drifted (worst `overviews` 267 rows vs 280 files,
    `drug/analgesics` 52 vs 63). The drift is invisible — no audit failed and no
    link broke, the tables just quietly under-reported.

    Note this only covers papers that arrive through --finish; pages written by
    other paths (deepseek-split, ad-hoc batch scripts, hand edits) still need
    `gen-category-landing.py --only <rel-path>` run for their folder.

    Non-fatal by design: a landing refresh failure warns and continues, because
    the paper itself is already committed and is the thing that matters.
    """
    changed: list[Path] = []
    # Resolve against REPO so both absolute paths (what WIKI.rglob yields at the
    # real call site) and repo-relative ones work; a stray ValueError in here
    # would abort cmd_finish after the paper was committed but before it pushed.
    folders = sorted({(REPO / wf).resolve().parent for wf in wiki_files})
    for folder in folders:
        try:
            if folder == WIKI:
                continue  # wiki root has no landing page
            rel = folder.relative_to(WIKI).as_posix()
            r = subprocess.run(
                [sys.executable, str(REPO / "scripts" / "gen-category-landing.py"),
                 "--only", rel],
                cwd=str(REPO), capture_output=True, text=True,
            )
            if r.returncode != 0:
                print(f"  [warn] landing refresh failed for {rel}: "
                      f"{r.stderr.strip() or r.stdout.strip()}")
                continue
            landing = folder / f"{folder.name}.md"
            if not landing.exists():
                print(f"  [warn] landing refresh produced no file for {rel}")
                continue
            _, out, _ = git(["status", "--porcelain", str(landing.relative_to(REPO))])
            if out.strip():
                changed.append(landing)
        except Exception as e:  # never let an index refresh sink a finished ingest
            print(f"  [warn] landing refresh errored for {folder}: {e}")
    return changed


# ── commands ──────────────────────────────────────────────────────────────────

def cmd_next():
    """Print next pending paper's stem + extracted text."""
    q = load_queue()
    pending = q.get("pending", [])
    if not pending:
        print("Queue is empty. All papers are ingested.")
        return

    entry = pending[0]
    stem = entry["stem"]
    pdf = PAPERS / f"{stem}.pdf"

    if not pdf.exists():
        print(f"ERROR: PDF not found: {pdf}")
        print(f"  Remove '{stem}' from queue pending manually.")
        return

    print(f"NEXT_STEM: {stem}")
    print(f"PDF_PATH:  {pdf}")
    print("=" * 60)
    text = extract_text(pdf)
    print(text)
    print("=" * 60)
    remaining = len(pending) - 1
    print(f"\nQueue: {remaining} more paper(s) after this one.")


# ── ingest-time content lint gate ───────────────────────────────────────────
# content-lint.py는 daily-audit 전용 signal(절대 block 안 함)이지만,
# 인제스트 시점엔 LLM이 방금 쓴 파일만 대상으로 삼아 gate로 쓴다.
# 검사 A(필수 섹션) + D(레거시 필드)만 — 전체 repo 스캔 아님.

_RE_THREELINE_EN = re.compile(r"three[\s\-]?line\s+summary", re.IGNORECASE)
_RE_THREELINE_KO = re.compile(r"세\s?줄\s?요약")


def _lint_stem_files(stem: str) -> list[str]:
    """Check A + D on just the files --finish is about to commit."""
    findings = []
    candidates: list[Path] = []
    src = SOURCES / f"{stem}.md"
    if src.exists():
        candidates.append(src)
    candidates.extend(sorted(WIKI.rglob(f"{stem}.md")))

    for p in candidates:
        try:
            text = p.read_text(encoding="utf-8")
        except OSError:
            continue
        rel = str(p.relative_to(REPO))

        # frontmatter parse
        fm_m = re.match(r"^---\n(.*?)\n---", text, re.DOTALL)
        fields: dict = {}
        if fm_m:
            for line in fm_m.group(1).splitlines():
                kv = re.match(r"^(\w+)\s*:\s*(.*)$", line)
                if kv:
                    fields[kv.group(1)] = kv.group(2).strip().strip('"').strip("'")

        # Check D: legacy confidence: field
        if "confidence" in fields:
            if "evidence_level" in fields:
                findings.append(
                    f"D/LEGACY-FIELD 'confidence:' + 'evidence_level:' 공존 → confidence 삭제 필요: {rel}"
                )
            else:
                val = fields["confidence"]
                findings.append(
                    f"D/LEGACY-FIELD 'confidence: {val}' → 'evidence_level:'로 개명 필요: {rel}"
                )

        # body (after frontmatter)
        body_m = re.match(r"^---\n.*?\n---\n?(.*)", text, re.DOTALL)
        body = body_m.group(1) if body_m else text

        lines = body.splitlines()
        has_en = any(re.match(r"^#{2,}\s+", ln) and _RE_THREELINE_EN.search(ln) for ln in lines)
        has_ko = any(re.match(r"^#{2,}\s+", ln) and _RE_THREELINE_KO.search(ln) for ln in lines)

        if not has_en:
            findings.append(f"A/MISSING-SECTION '## Three-line Summary': {rel}")
        if not has_ko:
            findings.append(f"A/MISSING-SECTION '## 세줄요약': {rel}")

    return findings


def cmd_finish(stem: str, force: bool = False):
    """Per-file commit + push + qmd. Mark stem as processed."""
    print(f"\n── finishing ingest for: {stem} ──")

    # 0. Content lint gate — commits 전에 검사
    lint_findings = _lint_stem_files(stem)
    if lint_findings:
        print("\n  ⚠️  content-lint gate findings:")
        for f in lint_findings:
            print(f"    {f}")
        if force:
            print("  [--force] 게이트 무시하고 계속합니다.\n")
        else:
            print(
                "\n  ❌ 인제스트 중단 — 위 항목을 수정 후 다시 --finish 하세요.\n"
                "     수정 없이 강행하려면: python3 scripts/ingest-one.py --finish "
                f"{stem} --force"
            )
            sys.exit(1)

    # 0-b. Source fidelity gate — 원문 대조. 형식이 아니라 내용(저자·DOI·제목·요약 수치·인용문)을 본다.
    print("\n  comparing with the original …")
    r = subprocess.run(
        [sys.executable, str(REPO / "scripts" / "source-fidelity-check.py"), stem, "--new"],
        cwd=str(REPO), capture_output=True, text=True,
    )
    print("    " + (r.stdout.strip() or r.stderr.strip()).replace("\n", "\n    "))
    if r.returncode != 0:
        if not force:
            print(
                "\n  ❌ 인제스트 중단 — 원문과 맞지 않습니다. papers/의 원문을 다시 읽고 고친 뒤 --finish 하세요.\n"
                "     직접 계산한 수치면 그 줄에 [calc], 위키의 해석이면 [inference]를 붙입니다.\n"
                "     원문을 눈으로 확인했는데도 막힐 때만 --force (deviation 로그에 기록됩니다)."
            )
            sys.exit(1)
        print("  [--force] 원문 대조 오류를 무시하고 계속합니다.\n")
        n = r.stdout.count("ERROR ")
        subprocess.run([sys.executable, str(REPO / "scripts" / "log-deviation.py"), stem, "step-skipped",
                        f"source-fidelity gate bypassed with --force ({n} errors)"], cwd=str(REPO))

    # 0-c. Independent meaning check — 기록이 없으면 경고만 (ingest-paper Step 7.6)
    ledger = REPO / "logs" / "meaning-check.tsv"
    checked = ledger.exists() and any(
        line.split("\t")[1:2] == [stem] for line in ledger.read_text(encoding="utf-8").splitlines()
    )
    if not checked:
        print("\n  ⚠️  의미 대조 기록 없음 (logs/meaning-check.tsv) — ingest-paper Step 7.6을 확인하세요.")

    # 1. Find all files belonging to this stem
    source_file = SOURCES / f"{stem}.md"
    wiki_files = list(WIKI.rglob(f"{stem}.md"))

    files_committed = 0

    if source_file.exists():
        commit_file(
            str(source_file.relative_to(REPO)),
            f"source: {stem}"
        )
        files_committed += 1
    else:
        print(f"  [warn] sources/{stem}.md not found — skipping")

    # papers artifact — only .txt is tracked (PDFs are gitignored).
    # PubMed-text ingests (source_collection: pubmed-text) carry a .txt that
    # must be committed; PDF ingests have no .txt and this block is skipped.
    paper_txt = PAPERS / f"{stem}.txt"
    if paper_txt.exists():
        commit_file(str(paper_txt.relative_to(REPO)), f"papers: {stem} text artifact")
        files_committed += 1

    for wf in sorted(wiki_files):
        rel = wf.relative_to(REPO)
        # derive category from path: wiki/{category}/{stem}.md
        parts = rel.parts  # ('wiki', 'category', 'stem.md') or deeper
        category = parts[1] if len(parts) >= 3 else "wiki"
        commit_file(str(rel), f"wiki({category}): {stem}")
        files_committed += 1

    # Category landing page(s) — the new paper must appear in its folder's table.
    # Without this the table drifts a little further out of date on every ingest
    # (see refresh_landing_pages docstring for the measured damage).
    for landing in refresh_landing_pages(wiki_files):
        landing_cat = landing.parent.relative_to(WIKI).as_posix()
        commit_file(
            str(landing.relative_to(REPO)),
            f"wiki({landing_cat}): 랜딩 인덱스 갱신 (+{stem})"
        )
        files_committed += 1

    # index.md — commit only if staged changes exist after adding
    rc, _, _ = git(["add", "index.md"])
    rc2, out, _ = git(["status", "--porcelain", "index.md"])
    if "M" in out or "A" in out:
        commit_file("index.md", f"index: add {stem}")
        files_committed += 1

    if files_committed == 0:
        print("  [warn] no files found to commit — did the ingest complete?")
        return

    # 2. Push
    print("\n  pushing to origin main …")
    rc, out, err = git(["push", "origin", "main"])
    if rc == 0:
        print("  ✓ pushed")
    else:
        print(f"  [warn] push failed: {err or out}")

    # 3. QMD update + embed
    print("\n  running qmd update && qmd embed …")
    env = {**os.environ, "PATH": f"/opt/homebrew/bin:{os.environ.get('PATH', '')}"}
    for cmd in [["qmd", "update"], ["qmd", "embed"]]:
        r = subprocess.run(cmd, cwd=str(REPO), capture_output=True, text=True, env=env)
        label = " ".join(cmd)
        if r.returncode == 0:
            print(f"  ✓ {label}")
        else:
            print(f"  [warn] {label}: {r.stderr.strip() or r.stdout.strip()}")

    # 4. Mark as processed in queue
    q = load_queue()
    q["pending"] = [p for p in q["pending"] if p["stem"] != stem]
    # avoid duplicate processed entries
    if not any(p["stem"] == stem for p in q.get("processed", [])):
        q.setdefault("processed", []).append({
            "stem": stem,
            "filename": f"{stem}.pdf",
            "processed": datetime.now(timezone.utc).isoformat(),
        })
    save_queue(q)
    print(f"\n  ✓ {stem} marked as processed in .ingest-queue")

    # 5. Next
    remaining = len(q["pending"])
    if remaining == 0:
        print("\n✅ Queue empty — all papers ingested.")
    else:
        print(f"\n📋 {remaining} paper(s) remaining. Run --next to continue.")


def cmd_status():
    q = load_queue()
    pending = q.get("pending", [])
    processed = q.get("processed", [])
    print(f"Pending : {len(pending)}")
    for p in pending:
        print(f"  {p['stem']}")
    print(f"Processed: {len(processed)}")


# ── entry point ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    args = sys.argv[1:]

    if not args or args[0] == "--status":
        cmd_status()
    elif args[0] == "--next":
        cmd_next()
    elif args[0] == "--finish":
        if len(args) < 2:
            sys.exit("Usage: ingest-one.py --finish <stem> [--force]")
        force = "--force" in args
        cmd_finish(args[1], force=force)
    else:
        print(__doc__)
