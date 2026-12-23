---
title: "Prediction models for early diagnosis of actinomycotic osteomyelitis of the jaw using machine learning techniques: a preliminary study"
authors: Choi Sun-Gyu, Lee Eun-Young, Lee Ok-Jun, Kim Somi, Kang Ji-Yeon, Lim Jae Seok
year: 2022
doi: 10.1186/s12903-022-02201-6
category: [oral-surgery]
source_collection: pubmed-text
full_text: true
pmid: "35524204"
pmcid: "PMC9074201"
source_url: https://pmc.ncbi.nlm.nih.gov/articles/PMC9074201/
text_path: /Users/oracleneo/llm-wiki/papers/choi-2022-machine-learning-actinomycotic-osteomyelitis-jaw.txt
text_filename: choi-2022-machine-learning-actinomycotic-osteomyelitis-jaw.txt
---

## Why Ingested

User-requested surveillance on actinomycosis. This Korean cohort compares actinomycotic with other jaw osteomyelitis, which the held osteomyelitis cohort does not do. → [[oral-surgery/fenelon-2023-osteomyelitis-jaw-major-complications-risk-factors]]

## Three-line Summary

Korean single-center retrospective study of 222 patients who had sequestrectomy for jaw osteomyelitis; Actinomyces was found histologically in 70 (31.5%).

Actinomycotic cases were linked to extraction as the presumed cause (OR 28.25 vs odontogenic infection) and antiresorptive drugs (OR 12.02); five machine learning models reached AUC 0.81 to 0.88.

The odds ratios are univariable, there was no external validation, and all 9 recurrences were in the Actinomyces group, 6 of them after less than 2 months of antibiotics.

## 세줄요약

악골 골수염 (Osteomyelitis)으로 부골제거술을 받은 222명의 국내 단일기관 후향연구; 조직검사상 방선균 (Actinomyces)은 70명(31.5%).

추정 원인이 발치인 경우(치성감염 대비 OR 28.25)와 골흡수억제제 (Antiresorptive Agent, ARA) 사용(OR 12.02)이 방선균성과 연관; 기계학습 모델 5종의 곡선하면적 (AUC)은 0.81~0.88.

오즈비는 단변량이고 외부검증이 없음; 재발 9명은 모두 방선균군이었고 그중 6명은 항생제 투여가 2개월 미만.

## Key Quotes

- "A total of 222 patients with osteomyelitis of the jaw were analyzed, and Actinomyces were identified in 70 cases (31.5%)." — Abstract
- "The AUC of the machine learning models ranged from 0.81 to 0.88." — Abstract
- "(odds ratio [OR] 28.25; 95% confidence interval [CI] 10.74–89.57, p < 0.001), ARA (OR 12.02; 95% CI 6.07–24.89, p < 0.001)" — Results
- "Among those, six were administered antibiotics for less than 2 months" — Discussion
- "Actinomyces was present in 41 of 57 (71.9%) patients taking ARA" — Discussion

## 1. Document Information

- **Journal**: BMC Oral Health 2022;22(1):164
- **DOI**: 10.1186/s12903-022-02201-6
- **PMID**: 35524204
- **Institution**: Department of Oral and Maxillofacial Surgery, Chungbuk National University Hospital, South Korea

## 2. Key Contributions

- Direct comparison of Actinomyces-positive and -negative jaw osteomyelitis
- Actinomyces in 71.9% of patients on antiresorptives vs 17.5% of those not on them
- Recurrence seen only in the Actinomyces group

## 3. Methodology and Architecture

- **Design**: retrospective, January 2015 to June 2020; 578 records screened, 222 included
- **Inclusion**: sequestrectomy; prior jaw radiotherapy excluded
- **Reference**: H&E histology with sulfur granules
- **Models**: logistic regression, random forest, neural network, support vector machine, gradient boosting; 70/30 split, five-fold cross-validation with 10 repeats

## 4. Key Results and Benchmarks

| Outcome | Result |
|---|---|
| Actinomyces-positive | 70 of 222 (31.5%) |
| Mean age, positive vs negative | 75.0 vs 62.3 years (p < 0.001) |
| Extraction vs odontogenic infection | OR 28.25 (95% CI 10.74–89.57) |
| Implant vs odontogenic infection | OR 12.21 (95% CI 3.17–59.54) |
| Antiresorptive agents | OR 12.02 (95% CI 6.07–24.89) |
| Diabetes mellitus | OR 1.04 (95% CI 0.54–1.96), not significant |
| Recurrence | 9 of 70 (12.9%) vs 0 |
| Random forest | accuracy 0.82, sensitivity 0.86, specificity 0.80, PPV 0.67, NPV 0.92 |

## 5. Limitations and Future Work

- Univariable odds ratios: extraction and antiresorptive use are likely to be confounded with each other [inference]
- H&E alone probably undercounts Actinomyces, as targeted staining shows (Brody 2022) [inference]
- No external validation; 66 patients in the test set
- Many positive cases on antiresorptives overlap with medication-related osteonecrosis

## 6. Related Work

- [[oral-surgery/fenelon-2023-osteomyelitis-jaw-major-complications-risk-factors]] — jaw osteomyelitis cohort on complications
- [[drug/mronj/russmueller-2016-mronj-actinomyces-infection-association]] — Actinomyces in 89% of medication-related osteonecrosis
- [[drug/mronj/brody-2022-targeted-histology-actinomyces-mronj]] — effect of targeted staining on detection
- [[oral-surgery/moghimi-2013-treatment-cervicofacial-actinomycosis-19-cases]] — extraction as the leading trigger

## 7. Glossary

- **Sequestrectomy**: removal of dead bone
- **AUC**: area under the ROC curve; 1.0 is perfect discrimination
- **ARA**: antiresorptive agent
