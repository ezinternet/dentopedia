---
title: "Frequency and features of medical emergencies at a teaching dental hospital in Saudi Arabia: a 14-year retrospective observational study"
authors: Al-Sebaei Maisa O
year: 2024
doi: 10.1186/s12873-024-00957-4
category: drug/medical-emergencies
source_collection: pubmed-text
full_text: true
pmid: "38475693"
pmcid: "PMC10935771"
source_url: https://pmc.ncbi.nlm.nih.gov/articles/PMC10935771/
text_path: /Users/oracleneo/llm-wiki/papers/alsebaei-2024-medical-emergencies-teaching-dental-hospital-saudi.txt
text_filename: alsebaei-2024-medical-emergencies-teaching-dental-hospital-saudi.txt
---

## Why Ingested

치과 응급의 방문당 분모는 위키에 [[drug/systemic-disease/obata-2021-medical-emergencies-dental-treatment-incidence]](0.0037%)와 [[drug/systemic-disease/zachar-2022-frequency-characteristics-medical-emergencies-australian]](0.037%) 둘뿐이고 10배 차이가 난다. 이 연구는 세 번째 분모(방문 1,722,252건)이자 실신·응급실 전원의 다변량 예측인자를 준 연구다. 또한 [[drug/systemic-disease/li-2026-syncope-in-dentistry-risk-factors]]가 "실신의 75%·39%"라고 쓴 수치의 원자료로 판단되어, 오버뷰의 2차 인용을 1차 자료로 교정하기 위해 인제스트했다.

→ [[drug/systemic-disease/obata-2021-medical-emergencies-dental-treatment-incidence]]

## Three-line Summary

Single-centre retrospective review of 300 medical-emergency incident reports over 1,722,252 patient visits at a Saudi teaching dental hospital (January 2008 to December 2022).

Incidence was 17.4 per 100,000 visits; syncope/presyncope led (187/300, 62.3%), then hypoglycaemia (36, 12%); 13% went to the emergency room and none died; having no procedure under way was associated with syncope (OR 4.22, 95% CI 1.59-11.17).

Among all emergencies 75.3% arose after local anaesthesia and 39.3% before the procedure, but these are timing categories for every emergency type, not syncope triggers, and only events that activated the response team were counted.

## 세줄요약

사우디 치과대학병원의 응급 보고서 300건을 방문 1,722,252건 대비로 분석한 단일기관 후향 관찰연구 (2008년 1월–2022년 12월).

발생률은 10만 방문당 17.4건, 실신·전실신 (Syncope/Presyncope) 187건(62.3%)이 1위, 저혈당 (Hypoglycemia) 36건(12%)이 2위였고 응급실 전원 13%, 사망 0건이었다. 시술을 받지 않던 상태가 실신과 연관됐다 (OR 4.22, 95% CI 1.59–11.17).

전체 응급의 75.3%가 국소마취 후, 39.3%가 시술 전에 발생했으나 이는 모든 응급의 시점 분류이지 실신의 유발 원인이 아니며, 응급팀을 호출한 사건만 집계됐다.

## 1. Document Information

- **Journal**: BMC Emergency Medicine 2024;24(1):41
- **DOI**: 10.1186/s12873-024-00957-4
- **PMID**: 38475693 · **PMCID**: PMC10935771
- **Institution**: King Abdulaziz University Dental Hospital, Jeddah, Saudi Arabia (single author)

## 2. Key Contributions

- Supplies the largest per-visit denominator of the three institutional series held in the wiki.
- Reports emergency-room transfer by diagnosis: syncope 5.9%, hypoglycaemia 8.3%, acute asthma 33.3%, chest pain 100%.
- Shows the youngest, healthiest patients dominate: 70% had no medical history and 39.7% were aged 18-30.
- Is the numerical source behind the trigger and timing figures quoted in Li 2026 (inferred from an exact match of the published tables).

## 3. Methodology and Architecture

Retrospective review of incident reports written by the in-house response team (nurse, emergency medical technician, on-call dentist). Included: patient events anywhere in the building, before, during or after treatment. Excluded: events handled without calling the team, incomplete reports, and non-patient events. Incidence = events / patient visits x 100,000. Multivariable logistic regression for syncope and for emergency-room transfer (R 4.2.2).

## 4. Key Results and Benchmarks

| Measure | Value |
|---|---|
| Events / visits | 300 / 1,722,252 = 17.4 per 100,000 (0.017%) |
| Annual range | 6 to 32.5 per 100,000 |
| Syncope incl. presyncope | 187 (62.3%); derived 10.9 per 100,000 visits |
| Hypoglycaemia | 36 (12%) |
| Hyperventilation / asthma / epinephrine reaction | 14 (4.6%) / 12 (4%) / 10 (3.3%) |
| Seizure | 6 (2%) |
| Allergic reaction | 1 (0.3%) |
| Mean age; female | 34.2 (SD 14.2) years; 66% |
| Local anaesthesia (all emergencies) | after 226 (75.3%), during 3 (1.0%), none 71 (23.7%) |
| Timing (all emergencies) | before procedure 118 (39.3%), during 98 (32.7%), after 84 (28%) |
| Disposition | home 60.7%, continued treatment 26.3%, emergency room 13%; deaths 0 |

**Adjusted predictors**

| Outcome | Predictor | OR (95% CI) | p |
|---|---|---|---|
| Syncope | No procedure vs extraction/surgery | 4.22 (1.59-11.17) | 0.004 |
| Syncope | ASA 2-3 vs ASA 1 | 0.54 (0.30-0.99) | 0.049 |
| ER transfer | General dental vs extraction/surgery | 0.32 (0.13-0.79) | 0.01 |
| ER transfer | ASA 2-3 vs ASA 1 | 3.56 (1.63-7.78) | 0.001 |
| ER transfer | Respiratory event vs syncope | 7.36 (2.09-25.90) | 0.002 |
| ER transfer | Other event vs syncope | 11.36 (4.41-29.26) | <0.001 |

Eleven of 187 syncope cases (5.9%) were transferred for prolonged syncope or unstable vital signs.

## 5. Limitations and Future Work

- Only team-activated events were counted, so 17.4 per 100,000 is a floor; faints managed quietly at the chair are missing.
- Every logistic model compares emergencies with other emergencies. The ORs describe the mix of events, not a patient's risk of fainting.
- Syncope and presyncope were merged; only 88 of 300 patients had loss of consciousness as the main symptom.
- 'Before procedure' includes events after the injection but before instrumentation: 39.3% were 'before' while only 23.7% had received no local anaesthetic. The figure therefore does not isolate anticipatory anxiety.
- Internal inconsistencies: the text says three panic attacks were transferred, the table says one (the table total of 39 fits one); the abstract calls ASA 2-3 'associated with syncope' without saying the association is inverse; the prose swaps the p values for respiratory (7.36) and other (11.36) ER-transfer ORs (p < 0.001 and p = 0.002) relative to Table 5 (0.002 and < 0.001, matching the CIs — Table 5 values used here); the period is called 14 years although January 2008 to December 2022 spans 15 calendar years.
- Single centre, single author, mostly student operators, young population.

## 6. Related Work

- [[drug/systemic-disease/obata-2021-medical-emergencies-dental-treatment-incidence]] — Japanese hospital, 3.66 per 100,000 visits; stricter case definition (emergency call plus IV line)
- [[drug/systemic-disease/zachar-2022-frequency-characteristics-medical-emergencies-australian]] — Australian dental school, 0.037% of services; syncope only 25.0%
- [[drug/systemic-disease/li-2026-syncope-in-dentistry-risk-factors]] — quotes this paper's all-emergency percentages as syncope percentages; use this page for the primary numbers
- [[drug/systemic-disease/smereka-2019-preparedness-and-attitudes-towards-medical]] — survey-based ranking; same first place for syncope
- [[drug/systemic-disease/greene-2021-adrenaline-rush-vasovagal-la-injection]] — epinephrine reaction vs vasovagal reaction at the injection

## 7. Glossary

- **MERT**: medical emergency response team; its activation defines a counted event
- **ASA class**: American Society of Anesthesiologists physical status
- **Presyncope**: prodrome without loss of consciousness; pooled with syncope here
