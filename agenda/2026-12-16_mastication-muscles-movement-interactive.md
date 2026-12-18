---
title: "저작근의 움직임 (개구·폐구·저작 주기) 인터랙티브"
type: agenda
date: 2026-12-16
status: done
owner: 원장
priority: P3
tags: [mastication, masticatory-muscles, masseter, temporalis, pterygoid, digastric, tmj, interactive]
source_wiki:   # v1(2026-12-16)엔 비어 있었음 — v5(2026-12-18) 서베일런스·기존 보유분으로 연결
  - wiki/tmj/sasa-2022-suprahyoid-masseter-emg-chewing-bolus-formation.md
  - wiki/tmj/murray-2022-lateral-medial-pterygoid-intramuscular-emg-speech-jaw-movement.md
  - wiki/tmj/kim-2026-kinematics-driven-musculoskeletal-model-jaw-opening-muscle-forces.md
  - wiki/tmj/mehl-2025-centers-of-rotation-terminal-hinge-axis-jaw-opening.md
  - wiki/overviews/masticatory-muscle-functional-activation-overview.md
output_wiki:
  - interactives/2026-12-16_mastication-muscles-movement.html
---

# Goal

SNS 해부 일러스트("Muscles of Mastication")의 구도·색을 차용해, 개구·폐구·저작 주기 동안 각 저작근이 언제 수축하고 늘어나는지 하악 움직임과 함께 보여주는 교육용 인터랙티브를 만든다.

# Input

- 위키 보유 논문 없음 (2026-12-16 grep `masseter`·`lateral pterygoid`·`저작근` — 교정·보톡스·EMG 논문만 있고 해부·기능 전용 페이지 0편).
- 따라서 기시·정지·작용·신경은 교과서 수준 해부 지식, 활성도는 교과서적 근전도 순서를 단순화한 값으로 하고 화면에 "실측 아님"을 명시한다.

# Output

- interactives/2026-12-16_mastication-muscles-movement.html

# Done Criteria

- [x] 측면 2D 모식도: 측두골·하악·설골, 측두근·교근·내/외측익돌근(상·하두)·이복근(전·후복)·악설골근·이설골근
- [x] 하악 운동학: 초기 회전(힌지) → 관절융기 따라 전방 활주, 절치 개구량·과두 활주량 표시
- [x] 개구 / 폐구·교합 / 저작 반복 / 슬라이더, 단계별 설명
- [x] 단계별 근육 카드 활성화 (수축 중·보조 수축·이완·늘어남·휴식) + 길이 변화 %
- [x] 근육·이름표·카드 클릭 → 기시·정지·작용·신경
- [x] 원본 일러스트 스타일 반영: 교근 부채꼴·하연 술 모양, 측두근 띠·상단 3D 면·건 수렴
- [x] operations-lint 통과
- [x] 배포 승인 후 status: done, commit·push (2026-12-16)

# Notes / Decisions

- 2026-12-16: 익돌근·설골상근은 하악지 내측(심층)이지만 보이도록 겹쳐 그림 — 화면 각주에 명시, "심층근 보기" 토글로 교근·측두근을 흐리게.
- 2026-12-16: 외측익돌근 상두는 폐구·교합 시 "안정화(원판 고정)"로 표시 — 하두와 반대 시기 활성.
- 2026-12-16: 인터랙티브 색인에 `anatomy`(해부·생리 — 저작근·악관절·구강구조) 카테고리 신설 후 배치 — 기존 `occlusion`(교합·TMD·이갈이)은 해부 교육 도구와 축이 달라서. 데미안님 승인.
- 2026-12-16: 라이트 고정(OPERATIONS §8) — 아티팩트 버전의 다크 모드 토큰 제거.
- 2026-12-17: 속도 버튼을 0.2× → 0.5× → 1× → 2× 4단계 순환으로 확장 (느린 관찰용 0.2× 추가). PAGE_VERSION 20261217-v3. 데미안님 요청.
- 2026-12-17: 최저 속도 0.2× → 0.1×로 교체 (0.1·0.5·1·2×). PAGE_VERSION 20261217-v4. 데미안님 요청.
- 향후 저작근 해부·EMG 관련 논문이 인제스트되면 source_wiki에 연결하고 활성도 값을 근거 기반으로 보정 검토.
- 2026-12-18 (v5, 근거 보완): 저작근 움직임 서베일런스 — PubMed 후보 6편 중 데미안님 승인 3편 인제스트(Sasa 2022 표면 근전도 20명·Murray 2022 근내 근전도 5명·Kim 2026 근골격 모델). Mezey 2022(교근 3층, 초록만)·Guo 2022(모델, 초록만)·Dinsdale 2021(TMD 비교 SR, 축 불일치)는 보류.
  - 반영: 개구 = 처음부터 회전+활주(Mehl 2025; 교과서 경첩→활주는 비교 토글) · 작업측/비작업측 보기(Sasa 2022 — 방향만 실측, 비작업측 교근 ×0.6·측두근/내측익돌근 ×0.75는 표시용 임의값으로 화면에 명시) · 외측익돌근 하두=개구 시작·내측익돌근=폐구 시작 정점(Murray 2022, 발화 과제) · 근육별 근거 배지(실측·모델·해부·교과서) · '근거 반영 범위' 박스.
  - 유지: 외측익돌근 상두 '폐구 안정화'는 교과서 표시로 남기고 미해결 명시(사체 0/10~40/40; Kim 2026 반대 예측은 검증 안 된 가설). 활성 %·길이 변화 % 숫자는 여전히 단순화 값 — 근육별 % 실측 논문 없음.
  - 시안을 scratchpad 사본으로 먼저 보여드리고 승인 후 반영 (feedback-simulator-anatomic-realism). PAGE_VERSION 20261218-v5.
  - 남은 근거 공백: 사람 상두 근전도, 근육 길이·근절 변화 %, 측두근·내측익돌근 해부, 저작 주기 전체 동시 근전도.
