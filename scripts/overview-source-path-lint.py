#!/usr/bin/env python3
"""
LLM Wiki — Overview Source-Path Lint (signal, non-blocking)

wiki/overviews/*.md frontmatter의 근거 목록(`source_papers:`·`source_wiki:` 등)에
적힌 경로가 실제 wiki 페이지로 이어지는지 검사한다.

왜 다른 감사로 충분하지 않은가:
  - link-integrity.py 는 **본문** `[[wikilink]]` 만 본다. frontmatter 목록은 위키링크가
    아니라 평문 경로라 대상 밖이다.
  - lint.py 는 frontmatter 필드의 존재·YAML 파싱만 보고, 목록 값이 실존하는지는 안 본다.
  - relations-audit.py 는 `relations:` 의 target 만 본다.
  즉 논문이 하위 폴더로 옮겨질 때(`drug/x` → `drug/anticoagulants/x`) overview의
  근거 목록은 옛 경로로 남아도 **모든 감사가 초록불**이었다.

  실측 근거 (2026-12-08): overview 401편의 목록 경로 2,869개 중 **191개(33편)**가
  끊겨 있었다. 전부 같은 stem 파일이 정확히 하나씩 존재 — 삭제가 아니라 이동 후
  미갱신이었다. 이 목록을 읽는 감사(self-claim-lint, overview-thesis-staleness 등)는
  끊긴 항목을 보이지 않게 다룬다.

검사 항목:
  (1) WARN  MOVED     경로가 없지만 같은 stem 파일이 하나 있음 → 고칠 경로 제안
  (2) WARN  AMBIGUOUS 경로가 없고 같은 stem 파일이 여러 개 → 사람이 골라야 함
  (3) WARN  MISSING   경로도 없고 같은 stem 파일도 없음 → 삭제·rename 의심

대상 필드: overview frontmatter의 **리스트 필드 전부**에서 `/`를 포함하고 공백이 없는
값. 단 `category`·`tags`·`aliases` 는 제외한다(카테고리 폴더명은 페이지가 아니다 —
`implants/surface/plasma` 같은 값이 오탐으로 나왔었다). 값의 `wiki/` 접두사·`.md`
접미사·`[[ ]]`·`|alias` 는 벗겨서 비교한다 — 두 형식이 실제로 섞여 있다.

Output: logs/{date}_overview-source-path.log

Usage:
    python3 scripts/overview-source-path-lint.py
    python3 scripts/overview-source-path-lint.py --stdout

Signal, non-blocking — 항상 exit 0. (AUDITS.md: signal, not gate)
"""

from __future__ import annotations

import argparse
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

import yaml

WIKI_ROOT = Path(__file__).resolve().parent.parent
WIKI_DIR = WIKI_ROOT / "wiki"
OVERVIEWS_DIR = WIKI_DIR / "overviews"
LOGS_DIR = WIKI_ROOT / "logs"

# 페이지 경로가 아닌 리스트 필드
NON_PATH_FIELDS = {"category", "tags", "aliases"}


def normalize(value: str) -> str:
    s = value.strip().strip("[]").split("|")[0].split("#")[0].strip()
    if s.startswith("wiki/"):
        s = s[len("wiki/"):]
    if s.endswith(".md"):
        s = s[:-3]
    return s


def build_stem_index() -> dict[str, list[str]]:
    idx: dict[str, list[str]] = defaultdict(list)
    for p in WIKI_DIR.rglob("*.md"):
        rel = p.relative_to(WIKI_DIR).with_suffix("").as_posix()
        idx[p.stem].append(rel)
    return idx


def read_frontmatter(path: Path) -> dict | None:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return None
    parts = text.split("---", 2)
    if len(parts) < 3:
        return None
    try:
        data = yaml.safe_load(parts[1])
    except yaml.YAMLError:
        return None  # YAML 파싱 실패는 lint.py(build-safety)의 영역
    return data if isinstance(data, dict) else None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--stdout", action="store_true", help="로그 파일 대신 stdout에만 출력")
    args = ap.parse_args()

    stems = build_stem_index()
    findings: dict[str, list[tuple[str, str, str, list[str]]]] = defaultdict(list)
    n_overviews = n_entries = 0

    for ov in sorted(OVERVIEWS_DIR.glob("*.md")):
        fm = read_frontmatter(ov)
        if fm is None:
            continue
        n_overviews += 1
        for field, val in fm.items():
            if field in NON_PATH_FIELDS or not isinstance(val, list):
                continue
            for item in val:
                if not isinstance(item, str):
                    continue
                target = normalize(item)
                if "/" not in target or " " in target:
                    continue
                n_entries += 1
                if (WIKI_DIR / f"{target}.md").exists():
                    continue
                cands = stems.get(target.rsplit("/", 1)[-1], [])
                kind = "MOVED" if len(cands) == 1 else ("AMBIGUOUS" if cands else "MISSING")
                findings[ov.name].append((kind, field, target, cands))

    counts = defaultdict(int)
    for items in findings.values():
        for kind, *_ in items:
            counts[kind] += 1
    total = sum(counts.values())

    lines = [
        f"# Overview source-path lint — {date.today().isoformat()}",
        "",
        f"overviews scanned: {n_overviews} · list path entries: {n_entries}",
        f"broken: {total} in {len(findings)} overviews "
        f"(MOVED {counts['MOVED']} · AMBIGUOUS {counts['AMBIGUOUS']} · MISSING {counts['MISSING']})",
    ]
    for ov_name, items in sorted(findings.items(), key=lambda x: (-len(x[1]), x[0])):
        lines += ["", f"## {ov_name} ({len(items)})"]
        for kind, field, target, cands in items:
            if kind == "MOVED":
                lines.append(f"  WARN MOVED     {field}: {target}  →  {cands[0]}")
            elif kind == "AMBIGUOUS":
                lines.append(f"  WARN AMBIGUOUS {field}: {target}  →  one of {', '.join(cands)}")
            else:
                lines.append(f"  WARN MISSING   {field}: {target}")
    report = "\n".join(lines) + "\n"

    if args.stdout:
        print(report, end="")
    else:
        LOGS_DIR.mkdir(exist_ok=True)
        out = LOGS_DIR / f"{date.today().isoformat()}_overview-source-path.log"
        out.write_text(report, encoding="utf-8")
        mark = "✅" if total == 0 else "⚠️ "
        print(f"{mark} overview source paths: {n_entries} entries in {n_overviews} overviews, "
              f"{total} broken (MOVED {counts['MOVED']} · AMBIGUOUS {counts['AMBIGUOUS']} · "
              f"MISSING {counts['MISSING']})")
        print(f"    → {out.relative_to(WIKI_ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
