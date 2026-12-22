---
title: "골유착 시간경과 스캔라인 인터랙티브 (ISQ·BIC·조직단계)"
type: agenda
date: 2026-12-15
status: done
owner: 원장
priority: P2
tags: [osseointegration, isq, stability-dip, bic, healing-timeline, interactive]
source_wiki:
  - wiki/overviews/stability-dip-fixture-treatment-decision-overview.md
  - wiki/immediate-implant/primary-stability/witoonkitvanich-2025-immediate-implant-stability-maxilla-mandible.md
  - wiki/implants/musskopf-2022-minipig-intraoral-implant-model-sr-ma.md
  - wiki/bone-biology/franchi-2005-peri-implant-osteogenesis-health-osteoporosis.md
---

# Goal

SNS 인포그래픽("Osseointegration over time")의 **세로 스캔라인 아이디어만** 차용해, 시간이 진행되면 ISQ 곡선·BIC 모식도·조직 치유 단계가 함께 바뀌는 인터랙티브를 만든다. 수치는 전부 위키 보유 논문에서 가져온다. 원본 인포그래픽의 과장된 수치(ISQ 25점 하락, BIC 0→90% 등간격 상승)는 쓰지 않는다.

# Input

- wiki/immediate-implant/primary-stability/witoonkitvanich-2025-immediate-implant-stability-maxilla-mandible.md — 상악 vs 하악 ISQ 시계열 (0–24주), 상악만 딥
- wiki/implants/isq/rosas-diaz-2023-rfa-mapping-nanostructured-hydroxyapatite.md — 토크별 딥 깊이·시점 (기술통계)
- wiki/implants/isq/canullo-2024-bioactive-surface-poor-bone-isq-stability.md — 생체활성 표면 vs 기존 중등도 거친 표면, 저밀도골 딥 유무
- wiki/implants/surface/bosshardt-2017-osseointegration-titanium-zirconia-review.md — 1차/2차 안정성 개념, 치유 단계, SLActive 조기 BIC
- wiki/implants/musskopf-2022-minipig-intraoral-implant-model-sr-ma.md — 시간별 BIC (2주/4주/>4주)
- wiki/bone-biology/franchi-2005-peri-implant-osteogenesis-health-osteoporosis.md — Day 0 → 6–12주 골 유형 순서
- wiki/implants/berglundh-2003-de-novo-alveolar-bone-formation.md — 1–2주 pitch 부위 골흡수·교체 (초록만)
- wiki/overviews/stability-dip-fixture-treatment-decision-overview.md — 딥 대응 종합

# Output

- interactives/2026-12-15_osseointegration-timeline-scanline.html

# Done Criteria

- [x] 시안 v1: 스캔라인 + ISQ 4개 데이터셋 + BIC 모식도 + 조직단계 레인
- [x] 데미안님 시안 검토·수정 (v2 모식도 재설계 · v3 혈병 단계 강조 · v4 잠입형 테이퍼 픽스쳐 · v5 비교표 삭제)
- [x] operations-lint 통과
- [x] 배포 승인 후 status: done, commit·push (2026-12-15)

# Notes / Decisions

- 2026-12-15: 시간축은 √(일수) 비선형 — 첫 2주에 조직 이벤트가 몰려 있어서 선형이면 뭉개진다.
- 2026-12-15: ISQ는 실측점만 표시하고 그 사이는 직선 연결 + "보간" 표시. 매끄러운 곡선을 지어내지 않는다.
- 2026-12-15: BIC는 동물(미니피그·개) 자료임을 명시. 측정점이 없는 구간(<2주)엔 숫자를 표시하지 않는다.
- 2026-12-15: 1차/2차 안정성 분해 곡선은 Bosshardt 2017 서술 기반 개념도로만 표시(수치 없음).

# References

- [[overviews/stability-dip-fixture-treatment-decision-overview]]
- [[overviews/osseointegration-foundations-implant-evidence-quality-overview]]
