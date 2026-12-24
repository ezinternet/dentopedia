---
title: "Halve the dose while maintaining image quality in paediatric Cone Beam CT"
authors: Oenning AC, Pauwels R, Stratis A, Vasconcelos KDF, Tijskens E, De Grauwe A, DIMITRA Research Group, Jacobs R, Salmon B
year: 2019
doi: 10.1038/s41598-019-41949-w
category: [radiology]
pdf_path: /Users/oracleneo/llm-wiki/papers/oenning-2019-halve-dose-paediatric-cone-beam-ct.pdf
pdf_filename: oenning-2019-halve-dose-paediatric-cone-beam-ct.pdf
source_collection: external
---

## Why Ingested

radiology 카테고리 소아 CBCT 선량 최적화의 핵심 실험근거(ALADAIP). [[radiology/hidalgo-rivas-2015-low-dose-cbct-anterior-maxilla-children]]의 소아 저선량 프로토콜과 짝을 이루고, [[radiology/lee-2021-dental-imaging-doses-web-dose-calculator]]가 보고한 소아 가산 문제의 해법 제시.

## Three-line Summary

In-vitro DIMITRA Research Group study using custom anthropomorphic paediatric phantoms and validated Monte Carlo dosimetry to compare 6 CBCT protocols for dose and image quality (blinded 4-point scoring by 3 observers).

A protocol of 70 kVp + 16 mAs + 180 µm voxel achieved ~45% average effective-dose reduction while maintaining image quality scores; counterintuitively, the two ultra-low-dose 400 µm protocols scored lowest in image quality and were unsuitable for anatomical assessment.

Smaller voxel size at reduced exposure outperforms large-voxel ultra-low-dose, operationalizing the ALADAIP principle: dose reductions in paediatric CBCT should not sacrifice spatial resolution.

## 세줄요약

맞춤형 소아 인체 팬텀과 검증된 몬테카를로 선량측정을 이용해 6개 CBCT 프로토콜의 선량·화질(맹검 4점 채점, 3명 평가)을 비교한 DIMITRA 연구 그룹의 체외 연구.

70 kVp + 16 mAs + 180 µm 복셀 프로토콜이 화질을 유지하면서 유효선량 약 45% 감소; 역설적으로 울트라 저선량 400 µm 프로토콜 2종은 화질 최하위로 해부학적 평가에 부적합.

소형 복셀·저노출 조합이 대형 복셀 초저선량보다 우수 — ALADAIP 원칙 적용 시 소아 CBCT에서 공간해상도를 희생하면 안 된다는 근거.

## 1. Document Information

- Title: Halve the dose while maintaining image quality in paediatric Cone Beam CT
- Authors: Oenning AC, Pauwels R, Stratis A, Vasconcelos KDF, Tijskens E, De Grauwe A, DIMITRA Research Group, Jacobs R, Salmon B
- Year: 2019 | Journal: Scientific Reports | DOI: 10.1038/s41598-019-41949-w
- Study type: in-vitro

## 2. Key Contributions

- Smaller voxel (180 µm) preserved image-quality scores and sharpness even with reduced kVp/mAs.
- ~45% average effective-dose reduction with 70 kVp + 16 mAs + 180 µm voxel.
- Both 400 µm/7.4 mAs 'ultra-low-dose' protocols scored lowest — unsuitable for anatomical assessment despite high observer confidence.

## 3. Methodology and Architecture

Custom anthropomorphic paediatric phantoms scanned in 6 CBCT protocols; blinded randomized 4-point quality scoring by 3 observers; air/PMMA-edge sharpness; effective dose via validated paediatric-voxel Monte Carlo.

## 4. Key Results and Benchmarks

Counterintuitively, keeping a fine voxel while lowering exposure beats coarse-voxel ultra-low-dose; quantitative dose–quality trade-off operationalizes the ALADAIP principle for children.

## 5. Limitations and Future Work

Phantom study (no patient diagnostic accuracy); single CBCT unit; observer image-quality scoring not task-specific diagnosis.

## 6. Related Work

- [[radiology/hidalgo-rivas-2015-low-dose-cbct-anterior-maxilla-children]] — 소아 저선량 CBCT 프로토콜
- [[radiology/lee-2021-dental-imaging-doses-web-dose-calculator]] — 소아 선량 가산 정량

## 7. Glossary

- ALADAIP: As Low As Diagnostically Acceptable, being Indication-oriented and Patient-specific
- kVp/mAs: 관전압/관전류·시간곱
- Voxel size: 복셀 크기 (해상도)
