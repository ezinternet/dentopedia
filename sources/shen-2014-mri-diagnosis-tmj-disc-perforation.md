---
title: "Magnetic resonance imaging applied to the diagnosis of perforation of the temporomandibular joint"
authors: Shen P, Huo L, Zhang SY, Yang C, Cai XY, Liu XM
year: 2014
doi: 10.1016/j.jcms.2014.01.001
category: [tmj]
source_collection: pubmed-text
full_text: false
pmid: "24530082"
source_url: https://doi.org/10.1016/j.jcms.2014.01.001
text_path: /Users/oracleneo/llm-wiki/papers/shen-2014-mri-diagnosis-tmj-disc-perforation.txt
text_filename: shen-2014-mri-diagnosis-tmj-disc-perforation.txt
---

## Why Ingested

사용자 요청(원판 천공 영상진단). MRI 천공 진단 정확도를 ROC로 처음 평가한 대표본(2,524관절) 기준 연구로, 이후 Kim 2021·Millón Cruz 2024가 모두 이 AUC 0.808을 비교 기준으로 삼는다.

→ [[tmj/machon-2017-tmj-disc-perforation-arthroscopy-retrospective]]

abstract-only — full text not retrieved (source: PubMed, [DOI](https://doi.org/10.1016/j.jcms.2014.01.001))

## Three-line Summary

Retrospective diagnostic-accuracy study (Shanghai, 2003–2010) of 1,845 consecutive internal-derangement patients (2,524 joints) whose MRI reads (positive / suspicious / negative) were compared with arthroscopic or open-surgical findings.

207 joints were perforated at surgery; MRI called 189 positive (102 true), 197 suspicious (42 perforated) and 2,138 negative (2,075 true); ROC AUC 0.808 (95% CI 0.77–0.85).

MRI has 'good' overall discrimination by AUC, but recalculated from the abstract's counts only about half of perforations were called positive — the high accuracy is driven by the many non-perforated joints (a point Kim 2021 makes explicitly); abstract-only.

## 세줄요약

후향 진단정확도 연구(상하이, 2003–2010) — 내부장애 연속 환자 1,845명(2,524관절)의 MRI 판독(양성/의심/음성)을 관절경 또는 개방수술 소견과 비교.

수술상 천공 207관절; MRI 양성 189(진양성 102), 의심 197(천공 42), 음성 2,138(진음성 2,075); ROC AUC 0.808 (95% CI 0.77–0.85).

AUC로는 '양호'하지만 초록 수치로 재계산하면 천공의 약 절반만 양성으로 판독 — 높은 정확도는 다수의 비천공 관절이 만든 것(Kim 2021이 명시적으로 지적); 초록만 확보.

## 1. Document Information

- **Citation**: Shen P, Huo L, Zhang SY, Yang C, Cai XY, Liu XM. Magnetic resonance imaging applied to the diagnosis of perforation of the temporomandibular joint. J Craniomaxillofac Surg 2014;42(6):874-8.
- **DOI**: 10.1016/j.jcms.2014.01.001 · **PMID**: 24530082
- **Study type**: retrospective
- **Access**: abstract only (closed access; no PMC record)

## 2. Key Contributions

- Largest held MRI-versus-surgery series for perforation (2,524 joints).
- First ROC-based (AUC) assessment of MRI for TMJ disc perforation, per Kim 2021.
- Three-level read (positive/suspicious/negative) exposes how many perforations sit in the 'suspicious' band.

## 3. Methodology and Architecture

- Retrospective consecutive series, 2003–2010; reference standard arthroscopy or open surgery.
- MRI reads graded positive / suspicious / negative; ROC in SPSS 16.0.

## 4. Key Results and Benchmarks

| MRI read | Joints | Perforated at surgery |
|---|---|---|
| Positive | 189 | 102 |
| Suspicious | 197 | 42 |
| Negative | 2,138 | 63 (2,075 true negative) |
| **Total** | 2,524 | 207 |

AUC 0.808 (0.77–0.85).

Derived from the abstract's counts (wiki calculation, not reported by the authors): positive-only sensitivity 102/207 = 49.3%, specificity 2,230/2,317 = 96.2%, PPV 102/189 = 54.0%; counting 'suspicious' as positive, sensitivity 144/207 = 69.6%, specificity 2,075/2,317 = 89.6%.

## 5. Limitations and Future Work

- Abstract-only — MRI sequences, reader number and the explicit radiographic criteria are not available.
- Class imbalance (207/2,524 perforated, 8.2%) inflates overall accuracy; Kim 2021 criticises exactly this.
- Mixed reference standard (arthroscopy or open surgery) — differential verification.
- Derived sensitivity/specificity figures above are wiki calculations from abstract counts.

## 6. Related Work

- [[tmj/kim-2021-deep-learning-mri-tmj-disc-perforation]] — uses AUC 0.808 as benchmark and critiques the imbalance
- [[tmj/millon-cruz-2024-mri-reliability-tmj-disc-perforation]] — AUC 0.791 with explicit sign criteria
- [[tmj/yura-2011-fat-saturated-t2-mri-disc-perforation]] — sequence-specific sign

## 7. Glossary

- **AUC**: Area under the receiver operating characteristic curve
