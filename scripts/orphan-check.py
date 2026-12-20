#!/usr/bin/env python3
"""
LLM Wiki — Orphan Check
Enforces 1:1 matching between papers/*.pdf and sources/*.md.

Rules:
  - Every PDF in papers/ must have a matching sources/{stem}.md
  - Every sources/{stem}.md must have a matching papers/{stem}.pdf
  - Orphan PDFs (no source) should be deleted
  - Orphan sources (no PDF) are a warning — PDF may have been lost
  - DANGLING pdf_path: a non-abstract source whose own `pdf_path:` points at
    a missing file (incl. `external` ingests, which the stem check exempts)
    → printed as a non-blocking warning; exit code unchanged

CI behaviour:
  papers/*.pdf is gitignored, so a CI checkout never has the full set of
  PDFs that sources/ was ingested against. Only the pubmed-text `.txt`
  artifacts are committed, so papers/ is no longer reliably *empty* in
  CI (it used to be, before any pubmed-text papers existed) — checking
  "CI and not pdfs" stopped short-circuiting once the first `.txt` was
  committed, and the 1:1 check silently started failing every Wiki Lint
  run again. The 1:1 check is fundamentally impossible in CI regardless
  of how many `.txt` files happen to be present, so we short-circuit
  unconditionally whenever $CI is set. The local invariant still
  matters — run `python3 scripts/orphan-check.py` on the host before
  pushing.

Usage:
    python3 scripts/orphan-check.py
"""

import os
import re
import sys
import unicodedata

PAPERS_DIR = "papers"
SOURCES_DIR = "sources"


def _stem_nfc(fname: str) -> str:
    """파일명 stem을 NFC 정규화로 반환.

    macOS HFS+/APFS는 한글 파일명을 NFD(자모 분리)로 저장,
    Linux는 NFC(완성형)가 기본. 두 플랫폼에서 동일 set 비교가
    되도록 정규화 후 stem 추출.
    """
    return unicodedata.normalize("NFC", os.path.splitext(fname)[0])


def _source_collection(fname: str) -> str:
    """sources/{fname}의 source_collection 값을 반환. 없으면 빈 문자열."""
    path = os.path.join(SOURCES_DIR, fname)
    try:
        with open(path, encoding="utf-8") as f:
            content = f.read(2000)
    except OSError:
        return ""
    m = re.search(r"^source_collection:\s*(.+)$", content, re.MULTILINE)
    if m:
        return m.group(1).strip().strip('"').strip("'")
    return ""


def _pdf_path(fname: str) -> str:
    """sources/{fname}의 pdf_path 값. 비었거나 null류면 빈 문자열.

    `[ \\t]*`로 같은 줄만 본다 — `\\s*`는 값이 빈 `pdf_path:` 줄에서 개행을
    넘어 다음 줄(`pdf_filename: …`)을 값으로 읽는다 (2026-12-20 실측: 이 실수로
    16건이 115건으로 부풀려 보고됐다).
    """
    path = os.path.join(SOURCES_DIR, fname)
    try:
        with open(path, encoding="utf-8") as f:
            content = f.read(3000)
    except OSError:
        return ""
    m = re.search(r"^pdf_path:[ \t]*(.*)$", content, re.MULTILINE)
    if not m:
        return ""
    v = m.group(1).strip().strip('"').strip("'")
    return "" if v.lower() in ("", "null", "~", "n/a", "none") else v


def _full_text_false(fname: str) -> bool:
    """sources/{fname}의 full_text 필드가 false면 True.

    source_collection 값은 pubmed-abstract/pubmed/abstract/pubmed/fulltext 등
    표기가 갈라져 있어(실측: llm-wiki 커밋 이력) 문자열 매칭으로는 abstract-only
    를 안정적으로 못 걸러낸다. full_text: false는 표기가 갈리지 않는 단일 필드라
    이걸로 직접 판단한다.
    """
    path = os.path.join(SOURCES_DIR, fname)
    try:
        with open(path, encoding="utf-8") as f:
            content = f.read(2000)
    except OSError:
        return False
    m = re.search(r"^full_text:\s*(\S+)$", content, re.MULTILINE)
    return bool(m) and m.group(1).strip().lower() == "false"


def main():
    pdfs = {
        _stem_nfc(f)
        for f in os.listdir(PAPERS_DIR)
        if f.endswith(".pdf") or f.endswith(".txt")
    }

    # PDF 없이 인제스트된 소스는 1:1 체크 면제:
    #   pubmed-abstract: 초록 전용
    #   pubmed-text: PubMed 전문텍스트 (PDF 미다운로드)
    #   pmc: PMC 전문텍스트 (PDF 미다운로드)
    #   external: Obsidian Copilot 등 로컬 모델 인제스트
    #   full_text: false: abstract/partial 인제스트
    NO_PDF_COLLECTIONS = {"pubmed-abstract", "pubmed-text", "pmc", "external"}
    all_src_fnames = [f for f in os.listdir(SOURCES_DIR) if f.endswith(".md")]
    srcs = {_stem_nfc(f) for f in all_src_fnames}
    abstract_only_stems = {
        _stem_nfc(f)
        for f in all_src_fnames
        if _source_collection(f) in NO_PDF_COLLECTIONS or _full_text_false(f)
    }

    # CI short-circuit: PDFs are gitignored, so a CI checkout never has the
    # full papers/ set sources/ was ingested against. This holds regardless
    # of how many pubmed-text .txt artifacts happen to be committed, so we
    # skip unconditionally in CI rather than gating on "papers/ is empty".
    if os.getenv("CI"):
        print(
            f"ℹ️   CI environment detected — papers/*.pdf is gitignored, so "
            f"the 1:1 check is not meaningful here. Skipping. "
            f"({len(srcs)} sources, {len(pdfs)} papers/ artifacts present.) "
            f"Run locally to verify papers↔sources match."
        )
        return

    orphan_pdfs = sorted(pdfs - srcs)   # PDF exists, no source → delete
    orphan_srcs = sorted((srcs - pdfs) - abstract_only_stems)   # Source exists, no PDF, not abstract-only → warn

    # Reverse check by declared path (2026-12-20). The stem-set check above
    # exempts every `external` source wholesale, yet external ingests DO carry
    # a pdf_path — so a lost PDF there was invisible and this script still
    # printed "1:1 match" (13 such pages found that day, plus 3 whose path was
    # mis-spelled). Here we follow each source's own `pdf_path:` and report
    # the ones that point at nothing. Abstract-only pages are skipped: a stale
    # pdf_path on them is noise, not a lost artifact.
    # Signal, not gate: a lost PDF often can't be recovered locally, and
    # blocking every ingest/audit on it would just train people to bypass this.
    dangling = []
    for fname in all_src_fnames:
        if _stem_nfc(fname) in abstract_only_stems and (
            _source_collection(fname) == "pubmed-abstract" or _full_text_false(fname)
        ):
            continue
        pp = _pdf_path(fname)
        if pp and not os.path.exists(pp):
            dangling.append((_stem_nfc(fname), pp))
    dangling.sort()

    has_errors = bool(orphan_pdfs or orphan_srcs)

    if dangling:
        print(f"⚠️   DANGLING pdf_path ({len(dangling)}) — source declares a PDF that is not on disk "
              f"(Rule #3 re-read impossible; non-blocking):")
        for stem, pp in dangling:
            print(f"    sources/{stem}.md → {pp}")

    if not has_errors:
        print(f"✅  1:1 match — {len(pdfs)} PDFs, {len(srcs)} sources")
        return

    if orphan_pdfs:
        print(f"❌  ORPHAN PDFs ({len(orphan_pdfs)}) — source file missing, delete these:")
        for stem in orphan_pdfs:
            print(f"    papers/{stem}.pdf")

    if orphan_srcs:
        print(f"⚠️   ORPHAN sources ({len(orphan_srcs)}) — PDF missing:")
        for stem in orphan_srcs:
            print(f"    sources/{stem}.md")

    sys.exit(1)


if __name__ == "__main__":
    main()
