---
title: "Deep learning and clustering approaches for dental implant size classification based on periapical radiographs"
authors: Ji-Hyun Park, Hong Seok Moon, Hoi-In Jung, JaeJoon Hwang, Yoon-Ho Choi, Jong-Eun Kim
year: 2023
date: 2023-10-05
doi: 10.1038/s41598-023-42385-7
source: park-2023-deep-learning-implant-size-classification.md
category: [digital-workflow]
evidence_level: retrospective
pdf_path: /Users/oracleneo/llm-wiki/papers/park-2023-deep-learning-implant-size-classification.pdf
pdf_filename: park-2023-deep-learning-implant-size-classification.pdf
source_collection: external
tags: [deep-learning, AI, implant-identification, periapical-radiograph, VGG16, k-means, implant-size, classification]
---

## Three-line Summary

Study (Sci Rep 2023) of VGG16 deep learning and k-means++ clustering for classifying the diameter (3.3, 4.1, 4.8 mm) and length (8, 10, 12 mm) of implants on periapical radiographs. All were Straumann Bone Level implants.

Per-class accuracy exceeded 0.994 for deep learning and 0.983 for clustering. Tuning improved AUC significantly in 6 of 9 classes for deep learning and 4 of 9 for clustering; this is before versus after tuning, not one method against the other.

The same 180 test images were used to pick and report the final model. Other systems were not tested, and the authors say comparison with dental professionals is still needed.

## 세줄요약

치근단 방사선 사진에서 임플란트 직경(3.3, 4.1, 4.8 mm)과 길이(8, 10, 12 mm)를 VGG16 딥러닝과 k-means++ 군집으로 분류한 연구(Sci Rep 2023). 모두 Straumann Bone Level 임플란트다.

군별 정확도는 딥러닝 0.994 초과, 군집 0.983 초과였다. 튜닝 뒤 AUC가 딥러닝은 9군 중 6군, 군집은 4군에서 유의하게 올랐는데, 이는 튜닝 전후 비교이지 두 방법을 견준 결과가 아니다.

같은 시험 사진 180장으로 최종 모델을 고르고 성능도 보고했다. 다른 시스템은 시험하지 않았고, 저자들도 치과 의료인과의 비교가 더 필요하다고 했다.

## Summary

Study (Sci Rep 2023) of VGG16 deep learning and k-means++ clustering for classifying the diameter (3.3, 4.1, 4.8 mm) and length (8, 10, 12 mm) of implants on periapical radiographs. All were Straumann Bone Level implants. Per-class accuracy exceeded 0.994 for deep learning and 0.983 for clustering. Tuning improved AUC significantly in 6 of 9 classes for deep learning and 4 of 9 for clustering; this is before versus after tuning, not one method against the other.

## Results

| Method | Per-class accuracy | AUC | Classes improved by tuning |
|---|---|---|---|
| VGG16 | > 0.994 | > 0.975 | 6 of 9 |
| k-means++ | > 0.983 | > 0.947 | 4 of 9 |

- Final VGG16 model classified 178 of 180 test images correctly.
- No statistical comparison between the two methods.

## Limitations

One implant line and nine sizes; no independent external validation; no comparison with clinicians.

## Related Papers
- [[digital-workflow/revilla-leon-2021-artificial-intelligence-implant-dentistry-sr]] — AI implant type recognition SR: 93.8–98% accuracy
- [[digital-workflow/oh-2023-deep-learning-osseointegration-prediction-radiographs]] — DL for osseointegration prediction from radiographs
