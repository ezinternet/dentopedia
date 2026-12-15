---
title: "Accuracy of complete- and partial-arch impressions of actual intraoral scanning systems in vitro"
authors: Andreas Ender, Moritz Zimmermann, Albert Mehl
year: 2019
doi: null
category: [digital-workflow]
pdf_path: /Users/oracleneo/llm-wiki/papers/ender-2019-accuracy-of-complete-and-partial.pdf
pdf_filename: ender-2019-accuracy-of-complete-and-partial.pdf
source_collection: external
---

## Why Ingested
Primescan 포함 당시 최신 IOS의 완전악/부분악 in-vitro 정확도를 같은 프로토콜로 비교한 근거로, 기존 Ender 그룹 완전악 정확도 논문([[digital-workflow/ender-2016-in-vivo-precision-of-conventional]])과 후속 임상 연구([[digital-workflow/ender-2026-complete-arch-accuracy-six-ios]]) 사이의 세대 간 비교 기준점이다.

## Three-line Summary
In vitro study comparing 1 conventional PVS impression and 8 IOS configurations (Trios3, Trios3 insane, CS 3600, Medit i500, iTero Element 2, CEREC Omnicam 4.6.1/5.0.0, Primescan) on a maxillary complete-arch reference cast (n=10 per group). Complete-arch trueness ranged from 16.3 [2.8] µm (conventional) to 89.8 [26.1] µm (Omnicam 4.6.1); precision ranged from 10.6 [3.8] µm (conventional) to 58.6 [38.4] µm (iTero). Partial-arch scans were more accurate (posterior best: conventional 9.7 [1.2] µm, Primescan 21.9 [1.5] µm), showing some IOS suitable for partial/full-arch but complete-arch remains challenging.

## 세줄요약
상악 완전악 기준모형에서 전통 PVS 인상 1종과 IOS 8개 구성(Primescan 포함)을 비교한 in-vitro 연구(n=10)다. 완전악 진도성(trueness)은 전통 16.3 [2.8] µm~Omnicam 4.6.1 89.8 [26.1] µm, 정밀도(precision)는 전통 10.6 [3.8] µm~iTero 58.6 [38.4] µm 범위였다. 부분악은 더 정확했고 후방 부분악에서 Primescan 21.9 [1.5] µm로 디지털 중 우수했으며, 완전악은 여전히 IOS에 도전적이지만 일부 기기는 임상 허용 범위였다.

## 1. Document Information
- **Journal**: International Journal of Computerized Dentistry 2019;22(1):11-19
- **DOI**: (not extracted from PDF copy)
- **Institution**: University of Zurich (Ender/Mehl group)

## 2. Key Contributions
- Compared contemporary IOS generations including Primescan for complete- and partial-arch accuracy.
- Used same reference-cast workflow to separate complete-arch, anterior, and posterior segment performance.
- Showed partial-arch accuracy substantially better than complete-arch for IOS; conventional still best overall.

## 3. Methodology and Architecture
- **Design**: In vitro accuracy study, maxillary feldspar-ceramic reference cast.
- **Groups (n=10):** Conventional PVS (President) control; Trios 3, Trios 3 insane, Carestream CS 3600, Medit i500, iTero Element 2, CEREC Omnicam 4.6.1, CEREC Omnicam 5.0.0, Primescan.
- **Analysis:** STL superimposition in GOM Inspect; (90-10)/2 percentile; trueness and precision for complete/anterior/posterior segments.

## 4. Key Results and Benchmarks
- **Complete-arch trueness median [IQR], µm:** CO 16.3 [2.8] ... PS  (reported among digital groups) ... OC4 89.8 [26.1] (worst reported in abstract).
- **Complete-arch precision median [IQR], µm:** CO 10.6 [3.8] ... iT 58.6 [38.4].
- **Partial-arch posterior trueness:** CO 9.7 [1.2] µm; Primescan 21.9 [1.5] µm (best digital reported in abstract).
- Significant differences among groups (p<0.05).

## 5. Limitations and Future Work
- In vitro only; no saliva/patient movement/soft-tissue effects.
- One reference cast and selected scanner software versions.
- Abstract-level extraction from available PDF copy; some group-wise values not fully transcribed.

## 6. Related Work
- [[digital-workflow/ender-2013-accuracy-of-complete-arch-dental]] — earlier full-arch accuracy method paper.
- [[digital-workflow/ender-2016-in-vivo-precision-of-conventional]] — in vivo complete-arch precision.
- [[digital-workflow/ender-2026-complete-arch-accuracy-six-ios]] — later in vivo complete-arch IOS comparison including Primescan.

## 7. Glossary
- **IOS (Intraoral Scanner, 구강내 스캐너)**: Device capturing intraoral surfaces digitally.
- **Trueness/Precision (진도성/정밀도)**: Deviation from reference / repeatability.
