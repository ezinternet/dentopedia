---
title: "In vivo precision of conventional and digital methods for obtaining quadrant dental impressions"
authors: Andreas Ender, Moritz Zimmermann, Thomas Attin, Albert Mehl
year: 2016
doi: 10.1007/s00784-015-1641-y
category: [digital-workflow]
pdf_path: /Users/oracleneo/llm-wiki/papers/ender-2016-in-vivo-precision-of-conventional-quadrant.pdf
pdf_filename: ender-2016-in-vivo-precision-of-conventional-quadrant.pdf
source_collection: external
---

## Why Ingested
완전악이 아닌 quadrant 인상(구치부 부분 인상)에서 전통/디지털 방식의 in-vivo 정밀도를 보완하는 근거로 추가했다. 완전악 연구([[digital-workflow/ender-2016-in-vivo-precision-of-conventional]])와 함께 IOS 적용 범위를 해석하는 기준이 된다.

## Three-line Summary
In vivo study (5 subjects, 15 superimpositions per method) comparing 2 conventional and 7 digital quadrant impression workflows using normal surface distance (Perc90_10). Conventional full-arch tray vinylsiloxanether was most precise (CI 18.8±7.1 µm), while triple tray was least precise (58.5±22.8 µm); digital systems ranged from 21.7±7.4 µm (T-Def) to 49.0±12.4 µm (ITE). Digital quadrant impressions achieved clinically sufficient precision, but deviation patterns differed by capture technology (tooth-surface local errors vs gingival/proximal variance).

## 세줄요약
5명 대상 in-vivo 반복 인상으로 2종 전통 방식과 7종 디지털 시스템의 quadrant 인상 정밀도(precision, Perc90_10)를 비교했다. 전통 금속 트레이 단일악 인상(CI 18.8±7.1 µm)이 가장 정밀했고 트리플 트레이(T-Tray 58.5±22.8 µm)가 가장 낮았으며, 디지털은 T-Def 21.7±7.4 µm~ITE 49.0±12.4 µm 범위였다. 디지털 quadrant 인상은 임상적으로 충분한 정밀도를 보였지만 캡처 방식에 따라 치아 표면 국소 오차 또는 치은/인접면 편차 패턴이 달랐다.

## 1. Document Information
- **Journal**: Clinical Oral Investigations 2016;20:1495-1504
- **DOI**: 10.1007/s00784-015-1641-y
- **Institution**: University of Zurich, Center of Dental Medicine

## 2. Key Contributions
- In vivo precision comparison for quadrant impressions across conventional and digital workflows.
- Showed digital quadrant precision can be comparable to conventional impressions, with system-specific differences.
- Identified distinct deviation patterns: single-shot systems more tooth-surface deviations; high-frame-rate systems more gingival/proximal deviations.
- Highlighted triple-tray local deformation at occlusal contact areas due to tray/net flexibility.

## 3. Methodology and Architecture
- **Design**: In vivo repeated-impression precision study.
- **Participants**: 5 fully dentate subjects; upper or lower jaw randomly selected.
- **Conventional**: CI (metal full-arch tray, Identium VSE heavy/light) and T-Tray (triple tray, Identium).
- **Digital**: T-Def, Lava COS, iTero, 3Shape Trios, Trios Color, CEREC Bluecam 4.0, Bluecam 4.2, CEREC Omnicam.
- **Analysis**: Best-fit superimposition, signed normal surface distance, Perc90_10 (80% surface deviation range/2), n=15 superimpositions per group.

## 4. Key Results and Benchmarks
- **Precision mean ± SD (µm):** CI 18.8±7.1, T-Def 21.7±7.4, TRI 25.7±4.9, TRC 26.1±3.8, BC4.0 34.2±10.5, OC 37.4±8.1, BC4.2 43.3±19.6, COS 47.7±16.1, ITE 49.0±12.4, T-Tray 58.5±22.8.
- **Statistics:** Kolmogorov-Smirnov non-normal; Levene unequal variances; Kruskal-Wallis and one-way ANOVA with post hoc Dunnett T3.
- **Pattern:** CI minimal deviations; T-Tray large local deviations at occlusal contact areas; digital systems showed either tooth-surface local deviations (COS/ITE/BC4.0/BC4.2) or gingival/proximal variance (T-Def/TRI/TRC/OC).

## 5. Limitations and Future Work
- Small sample (5 subjects), fully dentate only.
- Precision-focused in vivo design; trueness not directly measured intraorally.
- Results specific to evaluated hardware/software versions and workflow conditions.

## 6. Related Work
- [[digital-workflow/ender-2016-in-vivo-precision-of-conventional]] — same-group complete-arch in vivo precision study.
- [[digital-workflow/ender-2026-complete-arch-accuracy-six-ios]] — later same-group in vivo complete-arch IOS accuracy study.

## 7. Glossary
- **Quadrant impression**: Impression limited to a dental quadrant, often for single units/small FPDs.
- **Perc90_10**: Metric based on 10th/90th percentile surface distances; here divided by 2 to summarize 80% deviation.
- **Triple tray**: Dual-arch tray capturing prepared arch, opposing arch, and occlusal relationship simultaneously.
