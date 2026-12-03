---
title: "치과 미러 전면(FS) vs 후면(RS) 비교 인터랙티브"
type: agenda
date: 2026-12-03
status: done
owner: 원장
priority: P2
tags: [dental-mirror, front-surface-mirror, rear-surface-mirror, staff-education, interactive]
source_wiki:
  - wiki/dental-instruments/dental-mirror-2026-front-vs-rear-surface-reference-summary.md
  - wiki/dental-instruments/nagasawa-2025-vr-dental-mirror-technique-evaluation.md
  - wiki/dental-instruments/van-dis-1996-illuminated-vs-conventional-dental-mirror.md
---

# Goal

원장·위생사가 후면 미러 (Rear Surface, RS)와 전면 미러 (Front Surface, FS)의 차이(반사 경로·이중상·긁힘 내구성·판별법·용도·관리)를 그림으로 보며 비교할 수 있는 교육용 인터랙티브를 만든다.

# Input

- wiki/dental-instruments/dental-mirror-2026-front-vs-rear-surface-reference-summary.md — 핵심 근거(반사 횟수, 비교표, 손가락 테스트, 크기, 관리). 자료 3종의 근거 무게가 서로 다름
- wiki/dental-instruments/nagasawa-2025-vr-dental-mirror-technique-evaluation.md — 미러 테크닉 3지표(중심·크기·왜곡), 비주사용손 정밀도 저하
- wiki/dental-instruments/van-dis-1996-illuminated-vs-conventional-dental-mirror.md — 조명 미러가 우식 민감도를 높임(초록만)

# Output

- interactives/2026-12-03_dental-mirror-front-vs-rear.html

# Done Criteria

- [x] 반사 경로 단면도 (RS 2회 반사 vs FS 1회), 토글로 전환
- [x] 미러 속 상 비교 (RS 이중상 vs FS 단일상)
- [x] 손가락 테스트 그림
- [x] 장단점 비교표 + 근거 출처 배지(광학 / 교육리뷰 / 제조사 주장 / 초록)
- [x] 크기 번호 축척 그림 (#0=14 mm, 번호당 +2 mm)
- [x] 관리 체크리스트, 상황별 선택 가이드
- [x] 근거 공백 명시 (FS vs RS 임상비교 없음, 멸균 열화·교체주기 미상)
- [x] 라이트 고정, PAGE_VERSION + 30분 리프레시 블록, frontmatter agenda/source_wiki 백링크

# Notes / Decisions

- 2026-12-03: 개념도는 광학 원리 설명용이고 축척이 아님을 그림에 명시. 반사율 수치(로듐 ~90%, 프로토타입 99%)는 제조사 주장·초록 수준으로 배지 표시.
- 2026-12-03: 퀴즈는 넣지 않음 (요청 시에만 — lecture-quiz opt-in 규칙).
- 2026-12-03: 색인 카테고리는 `reference` (레퍼런스·유틸리티).

# References

- PubMed 서베일런스 2026-12-03: FS vs RS 직접 비교 임상연구 0편
