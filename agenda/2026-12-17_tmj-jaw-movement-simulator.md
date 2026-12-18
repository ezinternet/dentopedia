---
title: "턱관절 움직임 시뮬레이터 (개구·전방·측방·원판변위) 인터랙티브"
type: agenda
date: 2026-12-17
status: done
owner: 원장
priority: P3
tags: [tmj, condyle, mandibular-movement, bennett, disc-displacement, deviation, deflection, interactive]
source_wiki:
  - wiki/tmj/young-2015-internal-derangements-tmj-anatomy-diagnosis-management.md
  - wiki/tmj/kim-2012-diagnosis-treatment-temporomandibular-disorder.md
  - wiki/tmj/mehl-2025-centers-of-rotation-terminal-hinge-axis-jaw-opening.md
  - wiki/tmj/paddenberg-schubert-2025-bilateral-real-time-mri-rotation-translation.md
  - wiki/tmj/osama-2025-cbct-tmj-morphology-disc-displacement.md
  - wiki/tmj/taut-2024-condylar-parameters-and-mandibular-movement.md
  - wiki/tmj/lesic-2023-bennett-angle-condylar-jaw-movements.md
output_wiki:
  - interactives/2026-12-17_tmj-jaw-movement-simulator.html
---

# Goal

저작근 시뮬레이터가 동료 치과의사들에게 반응이 좋았던 것(2026-12-17)을 이어, 글로만 알던 하악 운동을 3개 시점(위에서 본 하악 + 좌·우 과두 시상단면)과 절치점 궤적(정면·수평면·시상면)으로 동시에 보여주는 교육용 시뮬레이터를 만든다. 기존 `2026-12-02_tmj-anatomy-pathology-explorer`(단면 상태 전환 탐색기)와 겹치지 않게 **연속 운동·좌우 비대칭(작업측/비작업측)·개구 경로**에 집중한다.

# Input

- Young 2015 — 개구 앞 절반 회전·뒤 절반 활주, 원판 11:30–12:30, DDwoR 개구제한 = 보조 개구 <40 mm, 과두 내측극이 후방으로 기울어짐.
- Kim 2012 — 편위(도중편향, deviation) → DDwR, 편향(종점편향, deflection) → DDwoR/유착, 관절성 장애에서 반대측 측방운동 제한.
- Bennett 운동·각, 작업측/비작업측, Christensen 현상, 외측익돌근 하두 작용은 위키 보유 논문 없음 (2026-12-17 QMD 확인) → 교과서 수준으로 단순화하고 화면에 "실측 아님" 명시.

# Output

- interactives/2026-12-17_tmj-jaw-movement-simulator.html

# Done Criteria

- [x] 위에서 본 하악(강체 3D 운동학) + 좌·우 과두 시상단면(관절와·관절융기·원판·후원판조직)
- [x] 7개 운동(v3에 양측 비정복성 추가): 개구 / 전방 / 우측방 / 좌측방 / 좌측 정복성 원판변위(편위·클릭) / 좌측 비정복성 원판변위(편향·개구제한)
- [x] 절치점 궤적 3면 (정면·수평면=고딕아치·시상면)
- [x] 반복·속도(0.1·0.5·1·2×)·슬라이더, 근거 태그
- [x] 시안 데미안님 확인 → 수정 → 승인
- [x] operations-lint 통과, 배포 승인 후 status: done, commit·push (2026-12-17)

## v5 — 근거 보완 (2026-12-18)

- [x] 서베일런스 9편 인제스트 (Mehl 2025, Paddenberg-Schubert 2025, Tăut 2024, Lešić 2023, Osama 2025, Krohn 2019, Woodford 2020, Radke 2019, Tüz 2022)
- [x] 시안(로컬 `.drafts/`, 비커밋) 데미안님 확인 → "둘 다"(형태 보완 + 본 시뮬레이터 반영)
- [x] 개구 = 회전·활주 결합 (회전 26.3°, 전방 14.3 mm, 하방은 관절융기 접촉으로 계산 ≈5 mm); 교과서 경첩→활주는 비교 토글
- [x] 과두 단면 재작도: Osama 2025 정상군 관절강·관절융기 경사·하악와 치수, 외이도·후관절돌기·외측익돌근 상/하두, 원판은 과두 밑에서 미끄러짐; CBCT/MRI 보기
- [x] 회전중심 패널 (Mehl 2025 평균 타원과 비교)
- [x] Bennett 각 ≈9° (Tăut 2024), 좌우 차 (Lešić 2023)
- [x] 데미안님 확인 → commit·push·배포 → status: done (2026-12-18)

# Notes / Decisions

- 2026-12-17: 기존 TMJ 해부 탐색기와 별도 도구로 새로 만들기로 결정 (데미안님 선택 "새 시뮬레이터 시안").
- 2026-12-17: 시상단면은 저작근 시뮬레이터와 같이 전방 = 오른쪽.
- 2026-12-17: 시안 v1은 "위에서 본 하악"을 치과 관례(환자 우측 = 화면 왼쪽)로 그렸으나, 전방이 위인 상방 시점에서는 환자 우측이 화면 오른쪽이어야 한다는 데미안님 지적으로 수정(v2). 위에서 본 하악·수평면 궤적은 환자 우측 = 화면 오른쪽, 정면 궤적만 마주 본 시점(환자 우측 = 화면 왼쪽). 과두 단면 순서도 좌측→우측으로 맞춤.
- 2026-12-17: 궤적 상자 제목에 "(환자 정면에서 바라볼 때)" 추가했다가 데미안님 요청으로 되돌림. 배포 승인.
- 2026-12-17: 원판변위에 "양측 원판변위 · 비정복성" 버튼 추가(v3) — 두 과두 모두 원판에 막혀 편향 없이 곧게 개구 제한(약 30 mm). 대칭 단순화, 교과서 수준. 편측 예시는 좌측만 유지(우측은 대칭이라 불필요 — 데미안님 의견).
- 2026-12-17: 정면 절치점 궤적을 "절치점 궤적" 제목으로 위에서 본 하악 아래로 이동(v4, 데미안님 요청). 오른쪽 궤적 상자에는 수평면·시상면만 남김.
- 2026-12-18: 실측 논문(Mehl 2025)이 "앞 절반 경첩 회전" 모델과 충돌 → 개구를 결합 운동으로 교체(v5). 해부 사실감 부족 피드백(상악동 시뮬레이터)을 반영해 시안을 먼저 보여드림.
- 2026-12-18: 시상 과두 경사 실측(Tăut 2024, Modjaw 약 49–51°)과 이 그림의 계산 경로(약 35–40°)가 다름 — 기준점·기준면 차이로 화면에 명시, 억지로 맞추지 않음. 하방 이동도 실측 5.5 mm 대비 약 5 mm.

