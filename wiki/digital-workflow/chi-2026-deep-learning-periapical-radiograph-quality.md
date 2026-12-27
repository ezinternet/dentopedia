---
title: "Deep learning-based assessment of periapical radiographic image quality"
authors: Xiuting Chi, Mingchao Wang, Yue Gao, Zhipu Ge
year: 2026
date: 2026-01-01
doi: 10.1038/s41598-026-35100-9
source: chi-2026-deep-learning-periapical-radiograph-quality.md
category: [digital-workflow]
evidence_level: retrospective
pdf_path: /Users/oracleneo/llm-wiki/papers/chi-2026-deep-learning-periapical-radiograph-quality.pdf
pdf_filename: chi-2026-deep-learning-periapical-radiograph-quality.pdf
source_collection: external
tags: [deep-learning, AI, periapical-radiograph, image-quality, ResNet50, quality-control, radiation-reduction]
---

## Three-line Summary

Retrospective deep-learning study (3,594 expert-annotated periapical radiographs from one centre) training seven ResNet50 models: one for tooth position and six for image defects (vertical angle, horizontal angle, crown coverage, apical coverage, cone cut, scratch).

On a 360-image test set, AUC was 0.997 for tooth position and 0.924–1.000 for defects (highest for horizontal angle and crown coverage, lowest for scratch).

All images came from one centre with the same equipment and only permanent teeth. Fewer retakes or lower dose were not tested; the authors call for multicentre external validation before clinical use.

## 세줄요약

단일 기관 치근단 방사선 사진 3,594장(전문가 판독)으로 ResNet50 모형 7개를 학습한 후향적 딥러닝 연구: 치아 위치 1개, 영상 결함 6개(수직각, 수평각, 치관 포함, 치근단 포함, 콘컷, 긁힘).

검사용 360장에서 AUC는 치아 위치 0.997, 결함 0.924–1.000(수평각과 치관 포함이 가장 높고 긁힘이 가장 낮음).

한 기관, 같은 장비, 영구치만 사용. 재촬영이나 선량 감소는 시험하지 않았고, 저자들은 임상 적용 전에 다기관 외부 검증이 필요하다고 했다.

## Summary

Retrospective deep-learning study (3,594 expert-annotated periapical radiographs from one centre) training seven ResNet50 models: one for tooth position and six for image defects (vertical angle, horizontal angle, crown coverage, apical coverage, cone cut, scratch). On a 360-image test set, AUC was 0.997 for tooth position and 0.924–1.000 for defects (highest for horizontal angle and crown coverage, lowest for scratch).

## Results

- Tooth position (10 classes): AUC 0.997.
- Defects: AUC 0.924 (scratch) to 1.000 (horizontal angle, crown coverage).

## Limitations

- One centre and one device, with a risk of domain shift.
- 360-image test set; permanent teeth only.
- No comparison with human performance in a clinical workflow; effects on retakes and dose were not measured.

## Related Papers
- [[digital-workflow/park-2023-deep-learning-implant-size-classification]] — DL applied to periapical radiographs for implant identification
- [[digital-workflow/singh-2025-intraoral-scanners-accuracy-umbrella-review]] — digital imaging accuracy context (IOS)
