---
title: "상악동 거상 시뮬레이터 (측방창 · 오스테오톰 · 골밀도화 · 수압) 인터랙티브"
type: agenda
date: 2026-12-18
status: done
owner: 원장
priority: P3
tags: [sinus-lift, transcrestal, lateral-window, osteotome, osseodensification, hydraulic, schneiderian-membrane, perforation, interactive]
source_wiki:
  - wiki/overviews/sinus-lift-technique-selection.md
  - wiki/overviews/transcrestal-maxillary-sinus-augmentation-overview.md
  - wiki/overviews/schneiderian-membrane-perforation-overview.md
  - wiki/overviews/lateral-window-design-size-position-overview.md
  - wiki/overviews/sinus-lift-perforation-risk-anatomy-overview.md
output_wiki:
  - interactives/2026-12-18_sinus-lift-elevation-simulator.html
---

# Goal

저작근·턱관절 시뮬레이터(2026-12-16·17)에 이어, 상악동 거상에서 슈나이더막(Schneiderian membrane)이 들리는 과정을 후방 상악 관상단면으로 보여 주는 동료·강의용 시뮬레이터를 만든다. 기존 `2026-06-12_sinus-perforation-risk-calculator`(숫자 계산기)와 겹치지 않게 **술식별 움직임 차이, 막 하중, 천공·수복, 잔존골 높이(RBH)에 따른 술식 선택**에 집중한다.

# Input

- `wiki/overviews/sinus-lift-technique-selection.md`: RBH 5 mm 임계값(OD 도입 시 4 mm), 직접법 96.9% vs 간접법 97.0%(Shah 2022), CBCT RBH 과소산정 ~1.86 mm(Ragher 2026), 무이식 조건(Duan 2017), 저 RBH 반대 신호(Shahood 2024), Farina 2018 이환 시간 경과, 창 처리 3방식 동등(Park 2024), 단임플란트 대안(Toledano 2022, Aleman 2025)
- `wiki/overviews/transcrestal-maxillary-sinus-augmentation-overview.md`: Lin 2025 FEA 하중표(1·3·5 mm), 박리 거리 2.35 vs 1.68 mm, Ceruso 2025, Huang 2026 천공 0% vs 34%, Huwais 2018 7.0 mm
- `wiki/overviews/schneiderian-membrane-perforation-overview.md`: 수복 후 생존 97.1 vs 97.7%(Schiavo 2024), 두께 cutoff 없음·U자형(Ke 2024), 치성 비후 30.4% vs 9.5%(Li 2026)
- `wiki/overviews/lateral-window-design-size-position-overview.md`: 창 크기 무관(Alalshaikh 2024), 창 상연 >11 mm 골내형 PSAA↑(Urechescu 2026), PSAA ~16 mm(Gulec 2025), 측벽 1.25 mm(Monje 2016)
- `wiki/overviews/sinus-lift-perforation-risk-anatomy-overview.md`: 격벽 OR 4.03(Yang 2024), 흡연 OR 1.58(Wang 2023), RRH <4 mm OR 4.68(Ye 2025)

# Output

- interactives/2026-12-18_sinus-lift-elevation-simulator.html

# Done Criteria

- [x] 후방 상악 관상단면: 협측벽·구개벽·동저·슈나이더막·치조정, RBH·임플란트 길이 슬라이더
- [x] 4개 술식 애니메이션(측방창 / 오스테오톰 / 골밀도화 / 수압), 단계별 재생·속도·스크럽
- [x] Lin 2025 FEA 막 하중 막대 그래프(1–5 mm 범위만, 범위 밖 표시)
- [x] 천공 재현 + 콜라겐막 수복 토글, 위험 신호(격벽·흡연·막 상태) 체크
- [x] RBH 기반 술식 선택 패널(근거 태그)
- [x] 시안 데미안님 확인 → 승인 (2026-12-18 배포 지시)
- [x] operations-lint 통과, 배포 승인 후 status: done, commit·push (2026-12-18)

# Notes / Decisions

- 2026-12-18: 후보 11개 중 데미안님 선택 "상악동 거상부터".
- 2026-12-18: 막 돔의 모양, 오스테오톰 타격 횟수, 골창 위치(동저 위 2 mm·높이 6 mm), 드릴 깊이(동저 1 mm 앞), 목표 거상 높이(임플란트 첨단 위 1 mm)는 설명용 단순화 — 화면에 "교과서 단순화" 태그로 명시. 돔의 박리 폭 비율만 Lin 2025 값(수압 2.35 vs 오스테오톰 1.68 mm)을 반영.
- 2026-12-18: 위험 인자는 확률로 합산하지 않음(위키에 다변량 모델 없음). 체크된 인자의 근거 수치만 나열.
