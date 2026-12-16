---
title: "생물학적 폭경(STA) 인터랙티브 — 참고 사진 기반 해부·수치·변연 시뮬레이터"
type: agenda
date: 2026-12-15
status: done
owner: 원장
source_wiki:
  - wiki/periodontics/vacek-1994-dimensions-human-dentogingival-junction.md
  - wiki/periodontics/hamasni-2017-biologic-width-restorative-dentistry.md
  - wiki/periodontics/schmidt-2013-biologic-width-dimensions-systematic-review.md
  - wiki/periodontics/jepsen-2018-workgroup3-consensus-supracrestal-tissue-attachment.md
  - wiki/periodontics/abdulkarim-2024-digital-assessment-supracrestal-tissue-attachment.md
output: interactives/2026-12-15_biological-width-sta-explorer.html
tags: [biologic-width, supracrestal-tissue-attachment, crown-lengthening, restoration-margin, interactive]
---

# Goal

사용자가 제공한 생물학적 폭경 참고 사진(Gargiulo 1961 / Vacek 1994 표)을 살려, 해부 구조·연구별 수치·변연-골정 거리 판단을 클릭으로 이해하는 인터랙티브를 만든다. 수치는 위키에 인제스트된 논문에서만 가져온다.

# Input

- wiki/periodontics/vacek-1994-dimensions-human-dentogingival-junction.md — 1994 사체 조직계측 (신규 인제스트)
- wiki/periodontics/hamasni-2017-biologic-width-restorative-dentistry.md — Gargiulo 1961 수치(0.69/0.97/1.07) 2차 인용 + 임상 BW 1.13 mm
- wiki/periodontics/schmidt-2013-biologic-width-dimensions-systematic-review.md — SR+MA 2.15–2.30 mm (신규)
- wiki/periodontics/jepsen-2018-workgroup3-consensus-supracrestal-tissue-attachment.md — 용어 교체 (신규)
- wiki/periodontics/abdulkarim-2024-digital-assessment-supracrestal-tissue-attachment.md — 치아 위치별 STAD
- wiki/periodontics/lanning-2003-surgical-crown-lengthening-biological-width.md · hamasni-2019-… — 치관연장 후 재형성 (신규)
- wiki/periodontics/castelo-baz-2021-restoration-margin-supracrestal-attachment-dogs.md — 변연-골정 0.5 vs 1.5 mm (신규)
- wiki/periodontics/alam-2024-… · padilla-avallos-2026-… · avila-ortiz-2026-… — 위반 기준·관리·표현형
- 외부 자료: 사용자 제공 참고 사진 (PerImplant GO 워터마크) — 로컬 전용, 저작권 확인 전 커밋 안 함

# Output

- interactives/2026-12-15_biological-width-sta-explorer.html

# Done Criteria

- [x] 사진 위 핫스팟(열구·JE·CT·치조정) + 사진 없을 때 SVG 도식 대체
- [x] 연구별 수치 비교 (출처 인라인)
- [x] 변연-골정 거리 시뮬레이터 (Alam <2 mm, Castelo-Baz, Lanning/Hamasni 2019 근거)
- [x] 사진 속 수치 검증 표

# Notes / Decisions

- 2026-12-17: 인터랙티브 색인 카테고리 perio → anatomy(해부·생리 — 저작근·악관절·구강구조)로 이동. 치은 부착 조직 구조 탐색기라 해부 축이 맞음. 데미안님 요청.
