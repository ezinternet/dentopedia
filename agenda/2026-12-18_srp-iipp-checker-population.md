---
title: "SRP(Kan Class I–IV) 즉시식립 적합성 체커 · 인종별 SRP 분포 비교 인터랙티브"
type: agenda
date: 2026-12-18
status: done
owner: 원장
priority: P3
tags: [immediate-implant, sagittal-root-position, srp, kan-classification, cbct, interactive]
source_wiki:
  - wiki/immediate-implant/anatomic-assessment/kan-2011-sagittal-root-position-immediate-implant-anterior.md
  - wiki/immediate-implant/anatomic-assessment/kong-2020-srp-maxillary-anterior-korean-population.md
  - wiki/immediate-implant/anatomic-assessment/habib-2024-srp-decision-making-immediate-implant-cbct.md
  - wiki/immediate-implant/anatomic-assessment/petaibunlue-2019-anterior-arch-root-position-angulation.md
  - wiki/immediate-implant/anatomic-assessment/abdul-2024-srp-maxillary-mandibular-anterior-cbct.md
  - wiki/immediate-implant/anatomic-assessment/rodrigues-2022-srp-brazilian-anterior-bone-housing-isd.md
  - wiki/immediate-implant/anatomic-assessment/espinoza-espinoza-2023-srp-alveolar-wall-thickness-peruvian.md
output_wiki:
  - interactives/2026-12-18_srp-iipp-checker-population.html
---

# Goal

Kan 2011 SRP 분류(Class I–IV)를 치종과 함께 고르면 즉시식립(IIPP) 적합성과 임상 체크포인트를 보여주고, 여러 인종 코호트의 SRP 분포를 한 화면에서 비교한다.

# Input

- Kan 2011 재인제스트(2026-12-18): 제목·저자 정정, Table 1 치종별 빈도, Discussion의 Class별 임상 함의.
- 분포 수치: 각 논문 PDF 표/초록 직접 확인(Kan, Kong, Habib, Petaibunlue, Abdul, Espinoza, Rodrigues ISD). Rodrigues 표현형 논문은 같은 코호트라 제외.

# Output

- interactives/2026-12-18_srp-iipp-checker-population.html

# Done Criteria

- [x] 탭 ① 치종 × Class 선택 → 판정·이유·체크포인트 3개 + 치종별 빈도(Kan·Habib·Petaibunlue·Abdul)
- [x] 탭 ② 7개 코호트 100% 누적 막대, 전체/치종별 전환, 호버 툴팁, 범례 SVG 외부
- [x] 계산·보정 값 명시(Abdul 좌우 평균, Petaibunlue 견치-견치 재계산·측절치 165 보정)
- [x] PAGE_VERSION 캐시 블록
- [x] operations-lint 통과
