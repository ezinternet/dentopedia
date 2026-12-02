---
title: "TMJ 기능해부 — 구조별 역할·정상·이상·병리 오버뷰 + 인터랙티브"
type: agenda
date: 2026-12-02
status: done
owner: 원장
priority: P2
tags: [tmj, anatomy, overview, interactive]
source_wiki:
  - wiki/overviews/tmj-functional-anatomy-structure-role-failure-overview.md
---

# Goal

TMJ 시상단면 해부 도식(원판 A/IZ/P·이중판대·외측익돌근·관절낭·과두·외이도)의 구조별 역할·정상·이상 소견·병리를 위키 근거로 묶고, 원장·위생사·환자 설명용으로 클릭해 볼 수 있는 인터랙티브로 배포한다.

# Input

- PubMed 해부 배치 8편 (2026-12-02 인제스트): wiki/tmj/young-2015-…, wilkie-2022-…, tamimi-2025-…, christo-2005-…, matsunaga-2009-…, antonopoulou-2012-…, ok-2026-…, pereira-1996-…
- wiki/overviews/tmj-retrodiscal-tissue-disc-displacement-overview.md — 후방조직 조직축 종합
- wiki/tmj/song-2023-understanding-tmj-osteoarthritis-pathophysiology.md — 골변화 5유형·모달리티 κ
- wiki/tmj/kakimoto-2024-…, alfaro-2025-…, coombs-2017-…, donahue-2023-…, yuan-2026-… — 후방조직 역학·신경·영상

# Output

- wiki/overviews/tmj-functional-anatomy-structure-role-failure-overview.md
- interactives/2026-12-02_tmj-anatomy-pathology-explorer.html

# Done Criteria

- [x] 8편 sources/·wiki/ 작성, lint 0 error
- [x] 오버뷰: 한국어 핵심요약 + 구조별 역할→정상→이상→병리 + 모순·근거수준·공백
- [x] 인터랙티브: 구조 클릭 → 4탭(역할/정상/이상/병리) + 근거 링크, 개구 단계·원판변위 상태 애니메이션
- [x] 모든 산출물 frontmatter에 agenda/source_wiki 백링크
- [x] index.md entry

# Notes / Decisions

- 2026-12-02: 사용자 제공 도식(Radiopaedia, CC BY-NC-SA)은 복제하지 않고 인터랙티브용 도식은 새로 그림 — 라이선스·재배포 문제 회피.
- 2026-12-02: 해부 8편 중 7편 페이월(OpenAlex closed) → abstract-only 인제스트. 전문 확보 시 Rule #3 경로로 갱신.
- 외측익돌근 상두의 원판 부착은 사체 4편이 상충 — 인터랙티브에서 단정하지 않고 표로 노출.

# References

- [[overviews/tmj-retrodiscal-tissue-disc-displacement-overview]]
