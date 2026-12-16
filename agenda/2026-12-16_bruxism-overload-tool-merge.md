---
title: "이갈이·저작근 과부하 결정 도구 — 중복 2판 통합"
type: agenda
date: 2026-12-16
status: done
owner: 원장
priority: P3
tags: [bruxism, masticatory-muscle, overload, implant, splint, botulinum-toxin, interactive, dedup]
source_wiki:
  - wiki/overviews/bruxism-muscle-overload-axis.md
  - wiki/implants/survival/chrcanovic-2020-isfpd-2to6-unit-9yr-bruxism.md
  - wiki/implants/survival/stoichkov-2018-analysis-of-the-causes-of.md
output_wiki:
  - interactives/2026-10-28_bruxism-overload-decision-tool.html
---

# Goal

인터랙티브 색인에 같은 제목("이갈이·저작근 과부하 결정 도구")으로 두 개(2026-08-26판, 2026-10-28판)가 떠 있던 중복을 하나로 정리한다.

# Input

- interactives/2026-08-26_bruxism-overload-decision-tool.html — 초판
- interactives/2026-10-28_bruxism-overload-decision-tool.html — 갱신판 (Vidal 2025 OR 패널, Shafiee 2025, Larsson 2023 추가)
- wiki/overviews/bruxism-muscle-overload-axis.md — 수치 대조용 (Chawki 2026 항목 확인)

# Output

- interactives/2026-10-28_bruxism-overload-decision-tool.html (통합판, PAGE_VERSION 20261216-v1)
- interactives/2026-08-26_bruxism-overload-decision-tool.html 삭제

# Done Criteria

- [x] 두 판 전문 대조 — 10-28판이 08-26판의 상위집합이고, 08-26판에만 Chawki 2026 SR 항목(생존 57.5–100%, 기계적 합병증 최대 60%, 스플린트 시 마모 1.8배↓)이 있음 확인
- [x] Chawki 항목을 overview 표와 대조해 통합판에 복원, "관찰연구" 단서 명시
- [x] 08-26판 삭제, 저장소 내 링크 없음 확인 (색인은 배포 시 재생성)
- [x] operations-lint 통과
- [x] commit·push (2026-12-16)

# Notes / Decisions

- 2026-12-16: 최신 10-28 파일명을 남김 — 더 많은 근거를 담은 판이고 오래된 판을 지우는 쪽이 자연스러움. 데미안님 요청.
- 2026-12-16: overview에는 있으나 두 판 모두에 없던 Stoichkov 2018(픽스처 파절 2.3%)·Chrcanovic 2020은 통합 직후 데미안님 요청으로 v2(20261216-v2)에 추가 — 근거 카드 2장 + 임플란트 보유 시 스플린트 카드에 설계 주의(캔틸레버·단관 ImpOC). 수치는 각 paper 페이지와 대조, Stoichkov는 초록만이라 효과크기 미기재.
