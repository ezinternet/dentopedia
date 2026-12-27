#!/usr/bin/env python3
"""
overview-h1.py — 오버뷰 본문 첫 줄의 제목(H1)을 frontmatter `title:`과 맞춘다.

왜 있는가
---------
qmd는 frontmatter `title:`을 읽지 않고 본문의 첫 제목 줄을 문서 제목으로 색인하며,
키워드 검색(BM25)에서 제목에 본문의 4배 가중치를 준다. H1이 없으면 모든 오버뷰의
제목이 "한국어 핵심요약"/"Three-line Summary"로 색인돼 그 가중치가 버려진다
(2026-12-27 실측: 412편 전부, 흡연 문항이 상위 5 밖으로 밀림).

반대로 Quartz는 `title:`을 페이지 제목으로 따로 그리므로 H1이 그대로 있으면 웹에
제목이 두 번 나온다. 그래서 배포 때 사본(quartz/content)에서만 `strip`으로 뺀다.

Usage:
    python3 scripts/overview-h1.py add              # wiki/overviews 에 H1 추가·갱신 (멱등)
    python3 scripts/overview-h1.py strip <DIR>      # DIR 하위에서 title과 같은 H1 제거 (배포 사본용)
    python3 scripts/overview-h1.py --selftest
"""

import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
OVERVIEWS = REPO / "wiki" / "overviews"

FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)
TITLE = re.compile(r"^title:[ \t]*(.+?)[ \t]*$", re.M)
# frontmatter 바로 다음에 오는 H1만 대상 — 본문 중간의 `# `은 건드리지 않는다.
LEADING_H1 = re.compile(r"\A\n*# (.+?)[ \t]*\n+")


def split(text: str):
    """(frontmatter 블록, title, 본문). title이 없으면 None."""
    m = FRONTMATTER.match(text)
    t = TITLE.search(m.group(1)) if m else None
    if not t:
        return None
    title = t.group(1)
    if len(title) >= 2 and title[0] == title[-1] and title[0] in "\"'":
        title = title[1:-1]
    return m.group(0), title, text[m.end():]


def leading_h1(body: str):
    m = LEADING_H1.match(body)
    return m.group(1) if m else None


def add_h1(text: str) -> str:
    parts = split(text)
    if not parts:
        return text
    head, title, body = parts
    if leading_h1(body) == title:
        return text
    body = LEADING_H1.sub("", body, count=1).lstrip("\n")
    return f"{head}\n# {title}\n\n{body}"


def strip_h1(text: str) -> str:
    parts = split(text)
    if not parts or leading_h1(parts[2]) != parts[1]:
        return text
    return parts[0] + "\n" + LEADING_H1.sub("", parts[2], count=1)


def apply(root: Path, fn) -> int:
    changed = 0
    for f in sorted(root.rglob("*.md")):
        old = f.read_text(encoding="utf-8")
        new = fn(old)
        if new != old:
            f.write_text(new, encoding="utf-8")
            changed += 1
    return changed


def selftest() -> int:
    page = '---\ntitle: "흡연 (Smoking: A)"\ndate: 2026-01-01\n---\n\n## 한국어 핵심요약\n\n# 본문 H1\n'
    added = add_h1(page)
    cases = [
        ("추가", "---\n\n# 흡연 (Smoking: A)\n\n## 한국어 핵심요약\n" in added),
        ("멱등", add_h1(added) == added),
        ("제목 변경 반영", "# 새 제목\n\n## 한국어" in add_h1(added.replace('"흡연 (Smoking: A)"', "새 제목"))),
        ("제거하면 원본", strip_h1(added) == page),
        ("title과 다른 H1은 보존", strip_h1(added.replace("# 흡연 (", "# 다른 (")) == added.replace("# 흡연 (", "# 다른 (")),
        ("frontmatter 없으면 그대로", add_h1("본문\n") == "본문\n"),
    ]
    for name, ok in cases:
        print(f"  {'✓' if ok else '✗'} {name}")
    return 0 if all(ok for _, ok in cases) else 1


def main() -> int:
    args = sys.argv[1:]
    if args == ["--selftest"]:
        return selftest()
    if args == ["add"]:
        print(f"H1 추가·갱신: {apply(OVERVIEWS, add_h1)}편")
        return 0
    if len(args) == 2 and args[0] == "strip" and Path(args[1]).is_dir():
        print(f"H1 제거: {apply(Path(args[1]), strip_h1)}편")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
