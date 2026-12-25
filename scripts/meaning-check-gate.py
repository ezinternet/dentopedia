#!/usr/bin/env python3
"""새로 인제스트한 논문에 의미 대조 기록이 없으면 커밋을 막는다 (INGEST.md Step 3.6).

  meaning-check-gate.py --staged   # pre-commit: 새로 추가되는 sources/·wiki/ 페이지
  meaning-check-gate.py STEM ...   # 지정한 논문

기록: logs/meaning-check.tsv (date, stem, PASS|FIXED, errors/overstated)
"""
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
LEDGER = REPO / "logs" / "meaning-check.tsv"


def recorded() -> set[str]:
    if not LEDGER.exists():
        return set()
    rows = (line.split("\t") for line in LEDGER.read_text(encoding="utf-8").splitlines())
    return {r[1] for r in rows if len(r) > 2 and r[2].strip() in ("PASS", "FIXED")}


def staged_stems() -> set[str]:
    """이번 커밋에서 새로 추가되는 논문 페이지의 stem. 기존 페이지 수정·이름 변경은 제외."""
    out = subprocess.run(
        ["git", "diff", "--cached", "--name-only", "-z", "--find-renames", "--diff-filter=A"],
        cwd=REPO, capture_output=True, text=True, check=True,
    ).stdout
    stems = set()
    for p in map(Path, filter(None, out.split("\0"))):
        if p.suffix != ".md":
            continue
        if p.parts[0] == "sources":
            stems.add(p.stem)
        elif p.parts[0] == "wiki" and (REPO / "sources" / p.name).exists():
            stems.add(p.stem)
    return stems


def main() -> int:
    args = sys.argv[1:]
    stems = staged_stems() if args == ["--staged"] else set(args)
    missing = sorted(stems - recorded())
    if not missing:
        return 0
    print("\n❌ 의미 대조 기록이 없습니다 (logs/meaning-check.tsv):")
    for s in missing:
        print(f"   - {s}")
    print("   ingest-meaning-checker 에이전트로 원문과 대조하고, 지적을 고친 뒤 기록하세요")
    print("   (ingest-paper Step 7.6 · INGEST.md Step 3.6).")
    return 1


if __name__ == "__main__":
    sys.exit(main())
