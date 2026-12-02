---
title: "Using deep learning to predict temporomandibular joint disc perforation based on magnetic resonance imaging"
authors: Kim JY, Kim D, Jeon KJ, Kim H, Huh JK
year: 2021
date: 2021-03-23
doi: 10.1038/s41598-021-86115-3
pmid: "33758266"
source: kim-2021-deep-learning-mri-tmj-disc-perforation.md
category: [tmj]
evidence_level: retrospective
source_collection: pubmed-text
full_text: true
pmcid: "PMC7988137"
source_url: https://pmc.ncbi.nlm.nih.gov/articles/PMC7988137/
text_path: /Users/oracleneo/llm-wiki/papers/kim-2021-deep-learning-mri-tmj-disc-perforation.txt
text_filename: kim-2021-deep-learning-mri-tmj-disc-perforation.txt
tags: [TMJ, disc-perforation, MRI, machine-learning, deep-learning, random-forest, multilayer-perceptron, disc-shape, bone-marrow, joint-space, Korea]
relations:
  - type: extends
    target: shen-2014-mri-diagnosis-tmj-disc-perforation
---

## Three-line Summary

Retrospective diagnostic-modelling study (Gangnam Severance, 2005–2018) of 299 joints in 289 patients undergoing open TMJ surgery (131 perforated, 168 not, surgically confirmed); experienced readers scored sagittal 3.0 T MRI features, then random forest and a multilayer perceptron were trained on 80% and validated on 20%.

On multivariable regression, amorphous disc shape (OR 44.92), eyeglass-shaped disc (11.72), low condylar marrow signal (3.47), bone-to-bone contact on opening (45.4) or closing (9.19), ≥2 condyle/fossa changes (3.79) and age (1.05/yr) predicted perforation; validation AUC was 0.940 for the MLP (sensitivity 85.2%, specificity 84.8%) and 0.918 for random forest (96.3% / 75.8%).

Disc shape carries the most information and a structured MRI read combined by a model beats a single-sign read — but the cohort is surgical (44% perforated), validation is a single internal 20% split, and the paper reports two different AUCs for disc shape alone (0.791 vs 0.630).

## 세줄요약

후향 진단모형 연구(강남세브란스, 2005–2018) — 개방 TMJ 수술 289명·299관절(수술 확인 천공 131, 비천공 168); 숙련 판독자가 3.0 T 시상면 MRI 특징을 점수화하고 랜덤 포레스트·다층 퍼셉트론 (Multilayer Perceptron, MLP)을 80%로 학습, 20%로 검증.

다변량 회귀에서 무정형 원판 (OR 44.92), 안경형 원판 (11.72), 과두 골수 저신호 (3.47), 개구 시 골-골 접촉 (45.4)·폐구 시 (9.19), 과두·와 변화 2개 이상 (3.79), 나이 (1.05/년)가 천공 예측인자; 검증 AUC는 MLP 0.940 (민감도 85.2%·특이도 84.8%), 랜덤 포레스트 0.918 (96.3%/75.8%).

원판 형태가 가장 많은 정보를 주며, 구조화 판독을 모형으로 결합하면 단일 징후보다 낫다 — 단 수술 코호트(천공 44%), 내부 20% 단일 분할 검증, 원판 형태 단독 AUC를 본문에서 0.791과 0.630 두 값으로 보고.

## Summary

Kim et al. reviewed 443 patients who had open TMJ surgery at Gangnam Severance Hospital (Yonsei University) between 2005 and 2018, excluding tumours, congenital deformity, inadequate MRI and prior total joint replacement or arthroplasty, leaving 299 joints in 289 patients: 131 with surgically confirmed perforation and 168 without. Two oral and maxillofacial surgeons and an oral and maxillofacial radiologist read sagittal 3.0 T MRI by consensus for disc shape (biconcave, folded, flattened, eyeglass-shaped, amorphous), T1 condylar marrow signal, fluid collection (G0–G3), disc displacement, joint-space narrowing (to bone-to-bone contact on closing or opening) and the number of condyle/fossa changes. Perforated joints were older (median 32 vs 27 years) and far more often amorphous (54.2% vs 10.7%). In multivariable regression, amorphous (OR 44.92) and eyeglass-shaped (11.72) discs, low marrow signal (3.47), bone-to-bone contact on opening (45.4) and closing (9.19), ≥2 condyle/fossa changes (3.79) and age were significant; fluid collection was not significant even univariately, and disc displacement lost significance after adjustment. Models trained on 80% and validated on 20% reached AUC 0.940 (MLP) and 0.918 (random forest), better than disc shape alone and than the prior MRI (0.808) and nomogram (0.889) reports. The authors argue that Shen 2014's high accuracy partly reflects class imbalance (207 of 2,524 perforated), and that human-read features with a modest model suit small datasets better than end-to-end CNNs.

## Key Contributions

- Quantified independent MRI predictors of perforation with odds ratios from a surgically verified cohort.
- Disc shape (amorphous/eyeglass) identified as the dominant feature by random-forest importance.
- Explicit critique of accuracy figures driven by class imbalance in earlier MRI studies.
- Shares R code (supplementary).

## Methodology

- Retrospective, 299 joints / 289 patients, open TMJ surgery 2005–2018, single centre (Korea).
- 3.0 T MRI (T1 TR 450/TE 20; T2 TR 2,900/TE 90; 3 mm), sagittal, consensus read by 3 experienced observers.
- Univariate + multiple logistic regression; random forest (500 trees) and MLP (Keras; hidden layers 32-16-1); 80/20 random split; AUC with DeLong and bootstrap tests.

## Results

| Feature (multivariable) | OR (95% CI) |
|---|---|
| Amorphous disc (vs biconcave) | 44.92 (5.84–975.71) |
| Eyeglass-shaped disc | 11.72 (1.55–251.4) |
| Low condylar marrow signal | 3.47 (1.48–8.56) |
| Bone-to-bone contact, opening | 45.4 (6.53–497.03) |
| Bone-to-bone contact, closed | 9.19 (1.51–70.15) |
| ≥2 condyle/fossa changes | 3.79 (1.75–8.58) |
| Age (per year) | 1.05 (1.02–1.09) |
| Female sex | 2.04 (0.76–5.83), NS |
| Late ADsR (vs normal/ADcR) | 0.94 (0.25–3.63), NS after adjustment |
| Fluid collection | NS (univariate) |

| Model (validation) | AUC | Sensitivity | Specificity |
|---|---|---|---|
| MLP | 0.940 (0.884–0.995) | 85.2% | 84.8% |
| Random forest | 0.918 | 96.3% | 75.8% |
| Disc shape alone | 0.791 (abstract/text) or 0.630 (Fig. 2 caption) | 80.8% | 63.0% |

## Limitations

- Surgical cohort with 44% perforation prevalence — far above clinic populations; PPV/NPV would differ.
- Single internal 80/20 split, no external validation; ~60 validation joints, so the AUC CI is wide (0.884–0.995).
- Features are human-read by consensus, so the model inherits reader expertise; not an image-level AI.
- Some small perforations may not have been identified at open surgery (authors' own limitation).
- Internal inconsistency: disc-shape-alone AUC reported as 0.791 (abstract) and 0.630 (Fig. 2 caption).
- Very wide CIs on the largest ORs (e.g. 5.84–975.71) reflect sparse cells (only 1 perforated biconcave disc).

## Related Papers

- [[tmj/shen-2014-mri-diagnosis-tmj-disc-perforation]] — benchmark AUC 0.808; class-imbalance critique
- [[tmj/millon-cruz-2024-mri-reliability-tmj-disc-perforation]] — disc deformity and marrow degeneration also independent
- [[tmj/iwanaga-2023-tmj-disc-perforation-cadaveric-condyle]] — bony changes accompany perforation
- [[tmj/song-2023-understanding-tmj-osteoarthritis-pathophysiology]] — bony change types
