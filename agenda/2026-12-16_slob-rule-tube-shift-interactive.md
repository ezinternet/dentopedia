---
title: "SLOB 규칙 (튜브 이동 협·설측 구별) 시뮬레이터 인터랙티브"
type: agenda
date: 2026-12-16
status: done
owner: 원장
priority: P3
tags: [slob, tube-shift, buccal-object-rule, radiology, periapical, interactive]
source_wiki: []   # 위키에 SLOB 논문 0편 (2026-12-16 확인)
output_wiki:
  - interactives/2026-12-16_slob-rule-tube-shift.html
---

# Goal

SNS 릴스("SLOB 규칙")의 **튜브 이동 → 결과 사진이 바로 옆에 바뀌는 구도**를 차용해, 튜브 각도를 움직이면 대상물이 기준 구조물 대비 어느 방향으로 움직이는지 실시간으로 보여주는 교육용 인터랙티브를 만든다. Same → Lingual / Opposite → Buccal.

# Input

- 위키 보유 논문 없음 (2026-12-16 qmd `SLOB`·`tube shift`·`buccal object rule` + grep 확인 — 0편).
- 따라서 임상 수치·역치는 넣지 않고 **점광원 중심투영 기하학**만으로 계산한다 (Rule #4 범위: 사실 주장 없음, 기하 원리 데모).

# Output

- interactives/2026-12-16_slob-rule-tube-shift.html

# Done Criteria

- [x] 시안 v1: 교합면 시점 장면 + 실시간 사진 + 3장 비교 + 퀴즈 모드 + 수직 이동 탭
- [x] 데미안님 검토 → v2: 관구가 아래(협측)에서 위(설측 센서)로 쏘는 구도, 사진을 장면 우측에 세로로 나란히
- [x] v3: 퀴즈 답(협측/설측) 버튼을 [? 퀴즈 모드] 바로 옆으로 이동
- [x] v4: 글자 크기 확대, SLOB 타일형 타이틀, 채도 강화 팔레트
- [x] v5: 실사용 피드백 — 글자·상하 간격·그림 크기 축소 (컴팩트 레이아웃)
- [x] operations-lint 통과
- [x] 배포 승인 후 status: done, commit·push (2026-12-16)

# Notes / Decisions

- 2026-12-16: 사진은 기준 구조물을 고정하고 대상물만 상대 이동시켜 표시 — 릴스와 같은 "기준 대비" 읽기 방식.
- 2026-12-16: 확대율·각도는 보기 쉽게 과장했다고 화면에 명시.
- 2026-12-16: 퀴즈 모드에서 깊이 슬라이더 위치가 정답을 노출하던 문제 수정(숨김 중 0으로 표시).
- 향후 SLOB/tube-shift 관련 논문이 인제스트되면 source_wiki에 연결하고 임상 예시(매복 견치, 협·설측 근관) 추가 검토.
