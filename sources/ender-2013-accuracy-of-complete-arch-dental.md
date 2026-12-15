---
title: "Accuracy of complete-arch dental impressions: a new method of measuring trueness and precision"
authors: Andreas Ender, Albert Mehl
year: 2013
doi: 10.1016/S0022-3913(13)60028-1
category: [digital-workflow]
pdf_path: /Users/oracleneo/llm-wiki/papers/ender-2013-accuracy-of-complete-arch-dental.pdf
pdf_filename: ender-2013-accuracy-of-complete-arch-dental.pdf
source_collection: external
---

## Why Ingested
완전악 인상 정확도(진도성 trueness/정밀도 precision)를 3D로 비교한 초기 방법론 논문으로, 이후 Ender 그룹의 in-vivo 완전악/부분악 스캔 정확도 연구([[digital-workflow/ender-2016-in-vivo-precision-of-conventional]])의 기준점을 제공한다.

## Three-line Summary
In vitro study using a steel reference model to evaluate a reference-scanner method for 3D trueness/precision of complete-arch impressions (5 conventional, 5 digital CEREC AC). Conventional polyvinylsiloxanether impression showed higher precision (12.5±2.5 µm) and trueness (20.4±2.2 µm) than digital CEREC AC (precision 32.4±9.6 µm, trueness 58.6±15.8 µm). The reference scanner itself was highly accurate (precision 1.6±0.6 µm, trueness 5.3±1.1 µm), supporting full-arch 3D deviation measurement.

## 세줄요약
강철 기준모형으로 완전악 인상의 3차원 진도성(trueness)·정밀도(precision) 측정법을 평가한 in-vitro 연구(전통 인상 5회, 디지털 CEREC AC 5회)다. 전통 폴리비닐실록산에테르 인상은 정밀도 12.5±2.5 µm·진도성 20.4±2.2 µm로 디지털 CEREC AC(정밀도 32.4±9.6 µm, 진도성 58.6±15.8 µm)보다 정확했다. 기준 스캐너 자체 정확도는 정밀도 1.6±0.6 µm, 진도성 5.3±1.1 µm로 보고되어 완전악 3D 편차 측정 방법의 타당성을 뒷받침했다.

## 1. Document Information
- **Journal**: Journal of Prosthetic Dentistry 2013;109:121-128
- **DOI**: 10.1016/S0022-3913(13)60028-1
- **Institution**: University of Zurich, Division of Computerized Restorative Dentistry

## 2. Key Contributions
- Proposed/validated a high-accuracy reference-scanner workflow for full-arch 3D trueness and precision measurement.
- Compared conventional polyvinylsiloxanether impression and CEREC AC digital impression on the same complete-arch model.
- Quantified both precision and trueness, showing conventional method superior at that time point.

## 3. Methodology and Architecture
- **Design**: In vitro accuracy study (steel reference model).
- **Conventional**: 5 impressions, Identium polyvinylsiloxanether, putty-and-wash, standard stock trays (ASA Permalock), poured in Type IV stone (CamBase) and scanned.
- **Digital**: 5 impressions with CEREC AC (Sirona).
- **Analysis**: Signed nearest-neighbor 3D superimposition; 90-10%/2 percentile metric for deviation summary.

## 4. Key Results and Benchmarks
- **Reference scanner:** precision 1.6±0.6 µm; trueness 5.3±1.1 µm.
- **Conventional impression:** precision 12.5±2.5 µm; trueness 20.4±2.2 µm.
- **Digital (CEREC AC):** precision 32.4±9.6 µm; trueness 58.6±15.8 µm.
- Conventional was significantly more accurate (p<0.001 for reported comparisons); digital showed larger/systematic deviations, especially toward posterior regions.

## 5. Limitations and Future Work
- In vitro steel model; does not capture intraoral factors (saliva, soft tissue, patient movement).
- Only one conventional material/technique and one digital system generation (CEREC AC Bluecam era).
- Findings reflect 2013-era scanner performance and cannot be generalized to current IOS generations.

## 6. Related Work
- [[digital-workflow/ender-2016-in-vivo-precision-of-conventional]] — later in vivo complete-arch precision study by the same group.
- [[digital-workflow/ender-2016-in-vivo-precision-of-conventional-quadrant]] — quadrant in vivo precision comparison.

## 7. Glossary
- **Trueness (진도성)**: Closeness of measurement to the true/reference geometry.
- **Precision (정밀도)**: Closeness of repeated measurements to each other.
- **Signed nearest-neighbor distance**: 3D surface deviation measured by nearest-point distance with sign indicating direction.
