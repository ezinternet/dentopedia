#!/usr/bin/env python3
"""
LLM Wiki — Content Lint (SIGNAL, non-blocking)

frontmatter lint(lint.py)이 못 보는 **본문 내용 규칙**을 결정론으로 검사한다.
LLM subagent 없이 스크립트만으로 돌아가는 저비용 signal — daily-audit에 물려
가시화만 하고 절대 block하지 않는다(저장소의 signal-not-gate 철학 준수).

다섯 검사:
  A. 필수 섹션      — 이중언어 세줄요약 쌍은 모든 페이지 필수. 유형별 앵커 추가.
  B. 태그 정합성    — heading 끝 대괄호 태그는 '확인' 또는 '미검증' 토큰을 포함해야 함.
                      (복합 변형 '[확인, 다만 수치는 미검증]' 등은 정상 통과)
  C. 계층 정합성    — wiki `source:` → sources/ 파일 실재 + wiki↔source pmid 일치.
  D. 레거시 필드    — frontmatter `confidence:`는 2026-07-15에 `evidence_level:`로
                      개명됐다(INGEST.md §evidence_level vocabulary). 감사·빌드
                      스크립트가 두 키를 모두 인식하도록 만들어져 있어 이 드리프트는
                      **어느 검사에도 안 걸린 채** 새 페이지로 계속 유입된다 —
                      2026-08-15 일괄 정리 시점의 잔여 36개가 전부 개명 이후 생성분,
                      최근 추가 wiki 페이지 120개 중 6개(5%)가 옛 키였다.
  E. 빈 요약 줄     — 본문에 `(incomplete)`만 있는 줄. 2026-07-05 세줄요약 3문단
                      일괄 변환(1cdb54afe)이 채우지 못한 자리에 남긴 표시다. 섹션
                      제목은 있으므로 A를 통과한다 — 2026-12-24 실측 813페이지.

의미 판단(요약↔Results 일치, confidence 정당성 등)은 여기서 하지 않는다 —
그건 결정론으로 못 잡으므로, 이 검사들이 남긴 잔여 드리프트가 유의미할 때만
별도 LLM 검증자로 올린다.

Usage:
    python3 scripts/content-lint.py           # full run (signal, exit 0)
    python3 scripts/content-lint.py --quiet    # findings only, no OK lines
    python3 scripts/content-lint.py --check A  # run only check A|B|C|D|E
"""

import os
import re
import sys
import argparse
from typing import Optional

WIKI_DIR = "wiki"
SOURCES_DIR = "sources"
# _lint: 감사 리포트, _meta: categories.md 등 라우팅 SSOT — 둘 다 논문/종합 페이지가
# 아니므로 세줄요약·source 규칙 대상이 아니다(빼지 않으면 영구 오탐으로 남는다).
SKIP_DIRS = {"_lint", "_meta"}
SKIP_FILES = {"index.md", "category-map.md"}

# heading에 태그로 쓰일 때 '검증 상태'를 표시하는 토큰. 이 중 하나를 포함하면 정상.
VALID_TAG_TOKENS = ("확인", "미검증")


def parse_frontmatter(content: str) -> Optional[dict]:
    m = re.match(r"^---\n(.*?)\n---", content, re.DOTALL)
    if not m:
        return None
    fields = {}
    for line in m.group(1).splitlines():
        kv = re.match(r"^(\w+)\s*:\s*(.*)$", line)
        if kv:
            fields[kv.group(1)] = kv.group(2).strip().strip('"').strip("'")
    return fields


def body_after_frontmatter(content: str) -> str:
    m = re.match(r"^---\n.*?\n---\n?(.*)$", content, re.DOTALL)
    return m.group(1) if m else content


def has_heading(body: str, pattern: str) -> bool:
    """본문에 `^#{2,} ...` heading 중 pattern(정규식, 대소문자 무시)에 맞는 게 있나."""
    rx = re.compile(pattern, re.IGNORECASE)
    for line in body.splitlines():
        if re.match(r"^#{2,}\s+", line) and rx.search(line):
            return True
    return False


# ── Check A: 필수 섹션 ────────────────────────────────────────────────
# 이중언어 세줄요약 쌍은 CLAUDE.md 언어정책상 모든 신규 페이지 필수.
REQ_THREELINE_EN = r"three[\s\-]?line summary"
REQ_THREELINE_KO = r"세\s?줄\s?요약"
REQ_KO_DIGEST = "한국어 핵심요약"            # overview 상단 콜아웃(`> [!summary] 한국어 핵심요약`)

# source: 필드가 실제 파일이 아니라 합성/플레이스홀더를 뜻하는 값들 — Check C 면제.
# "navigation" = 카테고리 랜딩 페이지(`authors: navigation`, `tags: [navigation,
# category-index, …]`) — 논문 1편에 대응하는 source 파일이 원래 없다. 2026-08-15
# 시점 120개로 C 검사 findings의 대다수였고, 전부 오탐이었다.
SOURCE_PLACEHOLDERS = {
    "n/a", "na", "none", "-", "overview", "synthesis", "multiple", "various", "navigation",
}


def check_a(path: str, body: str, ptype: str) -> list[str]:
    out = []
    if not has_heading(body, REQ_THREELINE_EN):
        out.append(f"A/MISSING-SECTION '## Three-line Summary': {path}")
    if not has_heading(body, REQ_THREELINE_KO):
        out.append(f"A/MISSING-SECTION '## 세줄요약': {path}")

    # overview: '한국어 핵심요약' 콜아웃은 CLAUDE.md상 무조건 필수(현재 100% 준수 → 회귀 가드).
    #           heading이 아니라 `> [!summary] 한국어 핵심요약` 콜아웃이므로 본문 substring으로 검사.
    if ptype == "overview" and REQ_KO_DIGEST not in body:
        out.append(f"A/MISSING-SECTION '한국어 핵심요약' 콜아웃 (overview 필수): {path}")
    # overview: 본문 첫 줄 H1이 없으면 qmd가 '한국어 핵심요약'을 문서 제목으로 색인한다.
    if ptype == "overview" and not re.match(r"\n*# \S", body):
        out.append(f"A/MISSING-H1 본문 첫 줄 '# 제목' 없음 → python3 scripts/overview-h1.py add: {path}")
    # NOTE: '## Summary'/7섹션 템플릿은 강제하지 않는다 — 오버뷰는 주제별 구조(Scope/Cluster/…),
    #       source는 압축형 섹션을 정당하게 쓰므로 강제 시 오탐만 늘고 signal 신뢰도가 깨진다.
    #       무조건 필수인 이중언어 세줄요약 쌍만 전 페이지 공통으로 검사한다.
    return out


# ── Check B: heading 끝 태그 정합성 ───────────────────────────────────
# 정책: heading 끝 대괄호 [ ... ] 는 "그 섹션 주장의 출처검증 상태" 전용 슬롯이고
#       어휘는 확인/미검증 이진(토큰 뒤 한정어 허용: '[확인 (수치), 적용은 미검증]').
#       순수 서술적 설명은 대괄호가 아니라 소괄호 ( ... ) 를 쓴다(검증선언과 구분) —
#       그래야 이 검사가 서술 주석을 오탐하지 않는다. Claude 종합·해석은 미검증 계열.
# heading 라인 끝의 [ ... ] 태그가 '확인'/'미검증' 토큰을 하나도 포함하지 않으면 드리프트.
# wikilink([[...]])·마크다운링크([..](..))는 배제.
TRAILING_TAG = re.compile(r"\[([^\[\]]+)\]\s*$")


def check_b(path: str, body: str) -> list[str]:
    out = []
    for i, line in enumerate(body.splitlines(), 1):
        if not re.match(r"^#{1,6}\s+", line):
            continue
        stripped = line.rstrip()
        # 마크다운 링크로 끝나면(`](url)`) 태그 아님
        if re.search(r"\]\([^)]*\)\s*$", stripped):
            continue
        m = TRAILING_TAG.search(stripped)
        if not m:
            continue
        inner = m.group(1)
        if not any(tok in inner for tok in VALID_TAG_TOKENS):
            out.append(f"B/BAD-TAG heading tag '[{inner}]' has no 확인/미검증 token: {path}")
    return out


# ── Check C: wiki↔source 계층 정합성 ─────────────────────────────────
def check_c(path: str, fields: dict, source_pmids: dict) -> list[str]:
    out = []
    src = fields.get("source", "").strip()
    if not src or src.lower() in {"null"} | SOURCE_PLACEHOLDERS:
        return out  # synthesis/overview 등 source 없는 페이지는 면제
    if (fields.get("evidence_level") or fields.get("confidence", "")).strip() == "synthesis":
        return out  # 합성 페이지는 단일 source 없음
    src_path = os.path.join(SOURCES_DIR, src)
    if not os.path.isfile(src_path):
        out.append(f"C/DANGLING-SOURCE source: '{src}' → sources/{src} 없음: {path}")
        return out
    # pmid 교차검증: 양쪽 다 있을 때만
    wiki_pmid = fields.get("pmid", "").strip()
    src_pmid = source_pmids.get(src, "").strip()
    if wiki_pmid and src_pmid and wiki_pmid != src_pmid:
        out.append(
            f"C/PMID-MISMATCH wiki pmid={wiki_pmid} vs source pmid={src_pmid} ({src}): {path}"
        )
    return out


# ── Check D: 레거시 frontmatter 키 ───────────────────────────────────
# `confidence:` → `evidence_level:` (2026-07-15 개명, forward-only).
# 소비 측 스크립트가 두 키를 모두 읽으므로 옛 키를 써도 **아무것도 깨지지 않는다** —
# 그래서 조용히 재유입된다. 값은 건드리지 않고 키만 바꾸면 되는 기계적 수정이라
# 발견 즉시 `scripts/migrate-confidence-field.py --apply`로 일괄 처리 가능.
def check_d(path: str, fields: dict) -> list[str]:
    if "confidence" not in fields:
        return []
    val = fields.get("confidence", "").strip()
    if "evidence_level" in fields:
        # 두 키 공존 — 소비 측은 evidence_level을 우선하므로 confidence는 죽은 값이다.
        return [
            f"D/LEGACY-FIELD 'confidence: {val}' + 'evidence_level: "
            f"{fields.get('evidence_level', '').strip()}' 공존 (confidence는 무시됨): {path}"
        ]
    return [f"D/LEGACY-FIELD 'confidence: {val}' → 'evidence_level:'로 개명 필요: {path}"]


# ── Check E: 채워지지 않은 요약 줄 ───────────────────────────────────
INCOMPLETE_LINE = re.compile(r"^\(incomplete\)[ \t]*$", re.MULTILINE)


def check_e(path: str, body: str) -> list[str]:
    n = len(INCOMPLETE_LINE.findall(body))
    return [f"E/INCOMPLETE-SUMMARY '(incomplete)' {n}줄: {path}"] if n else []


def page_type(path: str) -> str:
    if path.startswith(SOURCES_DIR + os.sep):
        return "source"
    if os.sep + "overviews" + os.sep in path:
        return "overview"
    return "wiki"


def index_source_pmids() -> dict:
    """sources/{stem}.md → pmid 매핑 (Check C용)."""
    m = {}
    for fn in os.listdir(SOURCES_DIR):
        if not fn.endswith(".md"):
            continue
        try:
            with open(os.path.join(SOURCES_DIR, fn), encoding="utf-8") as f:
                fields = parse_frontmatter(f.read()) or {}
            m[fn] = fields.get("pmid", "")
        except OSError:
            pass
    return m


def iter_pages():
    for base in (WIKI_DIR, SOURCES_DIR):
        for root, dirs, files in os.walk(base):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
            for fn in sorted(files):
                if not fn.endswith(".md") or fn in SKIP_FILES:
                    continue
                yield os.path.join(root, fn)


def main():
    ap = argparse.ArgumentParser(description="LLM Wiki content lint (signal)")
    ap.add_argument("--quiet", action="store_true", help="findings only")
    ap.add_argument("--check", choices=["A", "B", "C", "D", "E"], help="run only one check")
    args = ap.parse_args()

    only = args.check
    source_pmids = index_source_pmids()

    findings = []
    n_pages = 0
    for path in iter_pages():
        n_pages += 1
        with open(path, encoding="utf-8") as f:
            content = f.read()
        fields = parse_frontmatter(content) or {}
        body = body_after_frontmatter(content)
        ptype = page_type(path)

        if only in (None, "A"):
            findings += check_a(path, body, ptype)
        if only in (None, "B"):
            findings += check_b(path, body)
        if only in (None, "C") and ptype == "wiki":
            findings += check_c(path, fields, source_pmids)
        if only in (None, "D"):
            findings += check_d(path, fields)
        if only in (None, "E"):
            findings += check_e(path, body)

    # 집계 (검사별)
    buckets = {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0}
    for f in findings:
        buckets[f[0]] += 1

    status = "✅" if not findings else "⚠️"
    print(
        f"{status}  content-lint (signal): {n_pages} pages   "
        f"findings: {len(findings)}  [A/sections:{buckets['A']}  "
        f"B/tags:{buckets['B']}  C/cross-tier:{buckets['C']}  "
        f"D/legacy-field:{buckets['D']}  E/incomplete:{buckets['E']}]"
    )
    if findings and not args.quiet:
        print()
        for f in sorted(findings):
            print(f"  {f}")

    # SIGNAL: 절대 block하지 않음 — 항상 exit 0.
    sys.exit(0)


if __name__ == "__main__":
    main()
