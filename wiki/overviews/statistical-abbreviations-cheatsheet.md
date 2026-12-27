---
title: "Statistical Abbreviations Cheatsheet for Dental Literature"
authors: Synthesis page (no single source)
year: 2026
date: 2026-12-15
doi: null
source: null
category: evidence-appraisal
evidence_level: synthesis
pdf_path: null
pdf_filename: null
source_collection: internal
tags: [statistics, cheatsheet, abbreviations, biostatistics, critical-appraisal, p-value, confidence-interval, effect-size, meta-analysis, survival-analysis, diagnostic-accuracy]
---

# Statistical Abbreviations Cheatsheet for Dental Literature

## 한국어 핵심요약

> [!summary] 한국어 핵심요약
> - 핵심 명제: 치과 논문에서 자주 만나는 통계 약자를 분석 맥락 (기술·추론·효과크기·진단정확도·메타분석·회귀·생존·일치도·임상시험 분석군·결과평가 유형)별로 정리하고, 가장 자주 오용되는 6개 패턴을 신호로 표시한 cheatsheet. 2026-12-15 갱신: 유의수준 임계값 재분석(Habibzadeh 2024), 최소중요차이(MID), 결과평가 유형(Saleh 2026), "비유의 ≠ 효과 없음"(Singh 2026) 추가.
> - 기술통계: 표준편차 (Standard Deviation, SD)는 개별 데이터의 산포, 표준오차 (Standard Error, SE = SD/√n)는 평균 추정치의 정밀도 — **SE는 n이 커지면 줄지만 SD는 줄지 않는다**. 신뢰구간 (Confidence Interval, CI)은 "참값이 이 구간에 있을 확률 95%"가 아니다.
> - 추론통계: p값은 귀무가설 하에서 이만큼 극단적 데이터를 볼 확률이지 "귀무가설이 참일 확률"이 아니다. 큰 표본에서는 임상적으로 무의미한 차이 (예: MBL 0.1mm)도 p<0.001에 도달 — 항상 효과크기+CI와 함께 읽는다.
> - **0.05는 고정된 진리가 아니다 (Habibzadeh 2024)**: 코크란 RCT 22,500편을 다시 판정하면 p<0.05 유의 28.5% → p<0.005 기준 14.2% → 1종·2종 오류 가중합을 최소화하는 유연 임계값 기준 9.9%. 기존 "유의" RCT의 약 2/3가 탈락. 단 임계값을 낮추면 위음성이 늘어 공짜가 아니며, 이 재분석은 t검정·등분산 가정에 한정. [확인]
> - **비유의 ≠ 효과 없음 (Singh 2026)**: 검정력 부족한 소표본 치과 연구의 p≥0.05는 "근거의 부재"이지 "부재의 근거"가 아니다. 반대로 통계적 유의가 임상적 의미를 보장하지도 않는다 — 양방향 괴리. [확인]
> - **최소중요차이 (Minimal Important Difference, MID)**: 환자가 체감하는 가장 작은 차이. 예: 사랑니 발치 후 코르티코스테로이드의 진통 효과는 0–100 VAS에서 6시간 8.79점·24시간 8.89점 감소로 **통계적으로 유의하지만 사전 규정한 10점 문턱 미만**이라 "미미함"으로 판정됐다(Miroshnychenko 2023). [확인]
> - 효과크기: 오즈비 (Odds Ratio, OR)는 결과 발생률이 낮을 때 (<10%)만 위험비 (Risk Ratio, RR)에 근사하며, 흔한 결과 (임플란트주위 점막염 ~43%)에서는 위험을 과대평가. 위험차의 역수가 치료필요수 (Number Needed to Treat, NNT).
> - 진단정확도: 민감도 (Sensitivity, SnNOUT — 높으면 음성이 배제), 특이도 (Specificity, SpPIN — 높으면 양성이 확정). 양성예측도 (PPV)·음성예측도 (NPV)는 유병률 의존, 우도비 (Likelihood Ratio, LR)는 유병률 독립 (LR+ >10 강한 진단근거).
> - 메타분석: 이질성 지수 I² (0–40% 낮음, 75–100% 상당)는 **낮다고 임상적 동질성이 아니다**. RoB 2 (RCT용), ROBINS-I (관찰연구용), GRADE (RCT는 High에서, 관찰연구는 Low에서 시작), 깔때기도표 (funnel plot) 비대칭은 출판편향 시사.
> - 생존분석: 카플란-마이어 (Kaplan-Meier) 곡선, 로그순위검정 (log-rank), 위험비 (Hazard Ratio, HR)는 비례위험 가정이 핵심.
> - 일치도: 급내상관계수 (ICC, >0.9 우수), 카파 (κ, >0.8 거의 완벽 — 단 극단적 유병률에서 높은 일치율에도 낮은 κ가 나오는 유병률 역설). 블랜드-알트만 (Bland-Altman) 도표가 상관보다 선호됨.
> - 임상시험 분석군: 배정대로 분석 (Intention-to-Treat, ITT, 보수적·무작위화 이점 보존) vs 프로토콜 준수자만 (Per-Protocol, PP, 효능 과대평가 위험). 둘이 갈리면 탈락이 결과 관련일 가능성. 보고 품질은 CONSORT로 보되, 의심스러운 연구군에는 **선언된 추적기간 vs 실제 시험 기간의 정합성**을 대조하는 간단한 검사가 유효했다(Al-Abedalla 2022: 32편 중 38%만 정합). [확인]
> - 결과평가 유형 (Clinical Outcome Assessment, COA — Saleh 2026): 환자보고 (Patient-Reported Outcome, PRO)·임상의보고 (ClinRO)·관찰자보고 (ObsRO)·수행 (PerfO) 4종. 임플란트 상실은 판단이 필요 없는 생존 결과, 방사선 골수준은 객관적이지만 **간접 대리지표 (Surrogate/Biomarker)**, 원인별 상실(예: 임플란트주위염으로 인한 상실)은 ClinRO. 결과가 **평가변수 (Endpoint)**가 되려면 시점·가설·해석 가능성이 사전 규정돼야 한다. [확인, 전문가 의견]
> - 6대 오용 (논문 읽을 때 red flag): ① 흔한 결과에서 OR을 RR로 해석, ② p<0.05를 임상유의로 혼동, ③ CI 폭 무시, ④ SD↔SE 혼동, ⑤ ITT↔PP 차이 무시, ⑥ 소표본 비유의를 "효과 없음"으로 해석.

## Three-line Summary

A reference cheatsheet organizing statistical abbreviations common in dental literature by 10 analytical contexts: descriptive (M/SD/SE/CI/IQR), inferential (p-value/α/β/Power/1-β, Fisher's exact), effect size (OR/RR/HR/ARR/NNT/SMD/MID), diagnostic accuracy (Sn/Sp/PPV/NPV/LR/AUC), meta-analysis (MD/SMD/RR/OR pool/I²/RoB2/ROBINS-I/GRADE/funnel), regression (R²/β/AIC/BIC/VIF), survival (KM/log-rank/HR), reliability/agreement (ICC/κ/Bland-Altman), clinical-trial analysis sets (ITT/mITT/PP/CONSORT), and outcome-assessment types (COA: PRO/ClinRO/ObsRO/PerfO; surrogate vs endpoint).

Each term is paired with its standard definition and its most common misinterpretation in dental papers (e.g., SD vs SE conflation, OR treated as RR for common outcomes, p<0.05 equated with clinical significance, CI width ignored, ITT–PP discrepancy overlooked). The 0.05 threshold itself is not fixed: re-judging 22,500 Cochrane RCTs moves the significant share from 28.5% (p<0.05) to 14.2% (p<0.005) to 9.9% under an error-minimizing flexible threshold (Habibzadeh 2024), and a statistically significant effect can still fall below the minimal important difference (corticosteroid analgesia after third-molar surgery, 8.79–8.89 on a 0–100 VAS against a 10-point MID; Miroshnychenko 2023).

The six highest-yield reading red flags are: (1) OR interpreted as RR for common outcomes (e.g., peri-implant mucositis ~43%), which overestimates risk; (2) p<0.05 equated with clinical significance when n is large enough to detect a 0.1 mm MBL difference; (3) CI width dismissed when a confidence interval spans clinically inert to clinically critical; (4) SD/SE confusion that makes spread appear smaller than it is; (5) ITT/PP divergence ignored — when they differ, dropout is likely outcome-related; (6) a non-significant result from an underpowered study read as "no effect" — it is absence of evidence, not evidence of absence (Singh 2026).

## 세줄요약

치과 논문 통계 약자를 10개 맥락별로 정리한 치트시트: 기술통계(M/SD/SE/CI/IQR), 추론통계(p/α/β/Power/피셔 정확검정), 효과크기(OR/RR/HR/ARR/NNT/SMD/MID), 진단정확도(Sn/Sp/PPV/NPV/LR/AUC), 메타분석(MD/SMD/I²/RoB2/ROBINS-I/GRADE), 회귀(R²/β/AIC/BIC/VIF), 생존분석(KM/log-rank/HR), 일치도(ICC/κ/Bland-Altman), 임상시험 분석군(ITT/mITT/PP/CONSORT), 결과평가 유형(COA: PRO/ClinRO/ObsRO/PerfO, 대리지표 vs 평가변수).

각 용어마다 표준 정의 + 치과 논문에서 가장 흔한 오용을 쌍으로 제시(예: SD↔SE 혼동으로 산포 과소표시, 흔한 결과에서 OR을 RR로 오독 시 위험 과대평가, 큰 표본에서 p<0.05를 임상유의로 오역). 0.05 임계값도 고정값이 아니어서 코크란 RCT 22,500편을 다시 판정하면 유의 비율이 28.5%(p<0.05) → 14.2%(p<0.005) → 9.9%(유연 임계값)로 줄고(Habibzadeh 2024), 통계적으로 유의해도 최소중요차이(MID) 미만일 수 있다(사랑니 술후 스테로이드 진통 8.79–8.89점 vs MID 10점, Miroshnychenko 2023).

6대 독해 레드플래그: ①흔한 결과(임플란트주위 점막염 ~43%)에서 OR을 RR로 해석; ②n이 클 때 MBL 0.1 mm 차이도 p<0.001 → p<0.05 = 임상유의 혼동; ③CI 폭 무시; ④SD↔SE 혼동(오차막대가 실제보다 작아 보임); ⑤ITT↔PP 불일치 무시(갈리면 탈락이 결과 관련일 가능성); ⑥검정력 부족 연구의 비유의를 "효과 없음"으로 해석(Singh 2026: 근거의 부재 ≠ 부재의 근거).

## Summary
Reference cheatsheet for interpreting statistical reporting in dental research papers. Organized by analytical context: descriptive, inferential, effect size, diagnostic accuracy, meta-analysis, regression, survival analysis, reliability/agreement, and clinical trial analysis sets. Each entry pairs the standard definition with the most common misinterpretation observed in dental literature.

This is a synthesis page and is not derived from a single source paper; definitions are drawn from standard biostatistics references and cross-checked against the methodology papers already in `evidence-appraisal/`. For the underlying methods, Nam 2012 surveys the statistical methods used across medical studies, and Kiriakou 2014 frames the critical-appraisal skills an evidence-based-dentistry reader needs to interpret these abbreviations correctly rather than mechanically.

## 1. Descriptive Statistics

| Abbr | Term | Notes |
|---|---|---|
| **M** | Mean | Pulled by outliers in skewed distributions; compare to Median |
| **SD** | Standard Deviation | Spread of individual data; in normal distribution, M±1SD ≈ 68%, ±2SD ≈ 95% |
| **SE** | Standard Error (= SD/√n) | Precision of the mean estimate; **SE shrinks with n, SD does not** |
| **CI** | Confidence Interval (usually 95%) | "If sampling were repeated infinitely, 95% of CIs would contain the true value" — **not** "95% probability the true value lies in this interval" |
| **IQR** | Interquartile Range (Q1–Q3) | Used instead of SD for non-normal distributions |

**Trap.** Papers sometimes report error bars as SE while readers assume SD, making the apparent spread look smaller than it is. Always check the figure caption.

## 2. Inferential Statistics

| Abbr | Term | Notes |
|---|---|---|
| **p** | p-value | Probability of observing data this extreme **under the null hypothesis**; not "probability the null is true" |
| **α** | Type I error rate | Conventionally 0.05; adjust for multiple comparisons (Bonferroni, Holm, FDR) |
| **β** | Type II error rate | Conventionally 0.20 |
| **Power** | 1 − β | Conventionally 0.80; underpowered negative studies cannot conclude "no effect" |
| **α = 0.005** | Proposed stricter threshold | Re-judging 22,500 Cochrane RCTs: 28.5% significant at 0.05, 14.2% at 0.005, 9.9% under a flexible error-minimizing threshold (α ≤ 0.05, power ≥ 80%). Fewer false positives but more false negatives; analysis limited to Student's t test with equal variances (Habibzadeh 2024) |
| **Fisher's exact** | Fisher's exact test (2×2) | Use when any expected cell count < 5; p is conditional on the fixed margins; exact p-values are discrete and the two-sided test is conservative, so a threshold-adjacent p is weak evidence ([[evidence-appraisal/fisher-exact-test-p-value-interpretation]]) |

**Trap.** With large n, clinically meaningless differences (e.g., 0.1 mm MBL difference) can reach p < 0.001. Always read effect size + CI alongside p. Flechner 2011 walks through why a p-value alone, without the confidence interval and NNT, under-informs a clinical decision — the same triad (p + CI + NNT) should be demanded of every comparative result.

**Trap (the other direction).** A non-significant result from a small, high-variance dental study (microleakage, apical extrusion, many in-vitro designs) is absence of evidence, not evidence of absence (Singh 2026). Check power before reading p ≥ 0.05 as "no difference".

## 3. Effect Size — Most Important for Clinical Interpretation

| Abbr | Term | Notes |
|---|---|---|
| **OR** | Odds Ratio | Case-control studies, logistic regression. **Approximates RR only when outcome is rare (<10%); overstates risk for common outcomes** (e.g., peri-implant mucositis ~43%) |
| **RR** | Risk Ratio / Relative Risk | Cohort, RCT; intuitive interpretation |
| **HR** | Hazard Ratio | Survival analysis (implant survival, peri-implantitis-free survival); requires proportional hazards assumption |
| **RD / ARR** | Risk Difference / Absolute Risk Reduction | Basis for NNT |
| **NNT** | Number Needed to Treat (= 1/ARR) | NNT inflates when baseline risk is low |
| **NNH** | Number Needed to Harm | Same logic for adverse outcomes |
| **MD** | Mean Difference | Continuous outcome, same units |
| **SMD** | Standardized Mean Difference | Pools studies with different units (meta-analysis); Cohen's d: 0.2 / 0.5 / 0.8 ≈ small / medium / large |
| **MID / MCID** | (Minimal) Clinically Important Difference | Smallest difference patients notice. A significant effect below the MID is trivial: corticosteroid analgesia after third-molar surgery was 8.79 (6 h) and 8.89 (24 h) points lower on a 0–100 VAS, under the pre-specified 10-point threshold, which grounded ADA 2024 Rec 1.5 against corticosteroids as an analgesic add-on ([[drug/analgesics/miroshnychenko-2023-corticosteroids-third-molar-acute-pain-sr-ma]]) |

See [[evidence-appraisal/monaghan-2021-odds-ratios-relative-risk-absolute]] and [[evidence-appraisal/barraclough-2011-hazard-ratios-clinicians-biostatistics-primer]] for clinician-oriented walkthroughs.

## 4. Diagnostic Accuracy — Relevant to EAL, CBCT, MB2 Detection, Caries Detection

| Abbr | Term | Notes |
|---|---|---|
| **Sn** | Sensitivity | True-positive rate; **SnNOUT** (high Sn → negative test rules out) |
| **Sp** | Specificity | True-negative rate; **SpPIN** (high Sp → positive test rules in) |
| **PPV** | Positive Predictive Value | Depends on prevalence — same test, different population, different PPV |
| **NPV** | Negative Predictive Value | Same prevalence dependence |
| **LR+** | Positive Likelihood Ratio | **Prevalence-independent**; LR+ > 10 = strong diagnostic evidence |
| **LR−** | Negative Likelihood Ratio | LR− < 0.1 = strong rule-out |
| **AUC** | Area Under ROC Curve | 0.5 = chance; 0.7–0.8 acceptable; 0.8–0.9 excellent; >0.9 outstanding |
| **ROC** | Receiver Operating Characteristic | Plot of Sn vs (1 − Sp) across thresholds |

## 5. Meta-Analysis and Systematic Review

| Abbr | Term | Notes |
|---|---|---|
| **I²** | Heterogeneity index | 0–40% low; 30–60% moderate; 50–90% substantial; 75–100% considerable. **Low I² ≠ clinical homogeneity** |
| **τ²** | Between-study variance | Reported in random-effects models |
| **Q** | Cochran's Q | Heterogeneity test; underpowered when number of studies is small |
| **GRADE** | Grading of Recommendations, Assessment, Development and Evaluations | High / Moderate / Low / Very Low; RCTs start High, observational studies start Low |
| **PRISMA** | Preferred Reporting Items for Systematic Reviews and Meta-Analyses | 2020 update is current standard |
| **RoB 2** | Cochrane Risk of Bias 2 (for RCTs) | Five domains; outcome-specific |
| **ROBINS-I** | Risk Of Bias In Non-randomised Studies — of Interventions | Seven domains; for observational studies |
| **Forest plot** | Visual summary of effect sizes and CIs | Diamond = pooled estimate |
| **Funnel plot** | Effect size vs precision | Asymmetry suggests publication bias |

See [[evidence-appraisal/shin-wj-2015-systematic-review-meta-analysis-introduction]] and [[evidence-appraisal/shin-ih-2009-meta-analysis-critical-interpretation]].

## 6. Regression

| Abbr | Term | Notes |
|---|---|---|
| **β** | Regression coefficient | Standardized β allows cross-variable comparison; unstandardized retains units |
| **R²** | Coefficient of determination | Proportion of variance explained |
| **adj R²** | Adjusted R² | Penalizes for added variables |
| **AIC / BIC** | Akaike / Bayesian Information Criterion | Model comparison (lower = better); BIC more conservative |
| **VIF** | Variance Inflation Factor | Multicollinearity diagnostic; >5 or >10 = problematic |

## 7. Survival Analysis — Implant Survival, Peri-Implantitis-Free Survival

| Abbr | Term | Notes |
|---|---|---|
| **KM** | Kaplan-Meier curve | Cumulative survival, handles censoring |
| **Log-rank test** | Compares two KM curves | Non-parametric |
| **HR** | Hazard Ratio | Proportional hazards assumption critical; violation requires time-varying coefficients |
| **Median survival** | Time at which 50% survive | Standard summary statistic |

## 8. Reliability and Agreement — Common in ISQ, CBCT Measurement Studies

| Abbr | Term | Notes |
|---|---|---|
| **ICC** | Intraclass Correlation Coefficient | <0.5 poor; 0.5–0.75 moderate; 0.75–0.9 good; >0.9 excellent |
| **κ** (kappa) | Cohen's kappa for categorical agreement | <0.4 poor; 0.4–0.6 fair; 0.6–0.8 substantial; >0.8 almost perfect. **Prevalence paradox**: extreme prevalence can yield low κ despite high % agreement |
| **Bland-Altman plot** | Agreement between two measurement methods | Bias + 95% Limits of Agreement (LoA); preferred over correlation |
| **CV** | Coefficient of Variation (= SD/M × 100%) | Compares measurements with different units |

## 9. Clinical Trial Analysis Sets

| Abbr | Term | Notes |
|---|---|---|
| **ITT** | Intention-to-Treat | Analysis by randomization assignment; conservative; preserves randomization benefit |
| **PP** | Per-Protocol | Only protocol-adherent participants; risks overestimating efficacy |
| **mITT** | Modified ITT | Definition varies across studies (e.g., at least one dose received); check paper's definition |
| **CONSORT** | Consolidated Standards of Reporting Trials | RCT reporting checklist. For a suspicious trial cluster, also check **timeline consistency** (declared follow-up vs actual trial duration): in 32 SRP-adjunct RCTs from one group, all scored low on CONSORT and only 38% had consistent timelines ([[evidence-appraisal/al-abedalla-2022-unusual-findings-trials-evaluating-adjuncts]]) |

## 10. Outcome-Assessment Types — Implant and Patient-Centred Research

Terminology from Saleh 2026 (narrative review, expert opinion — a terminology guide, not an evidence synthesis).

| Abbr | Term | Notes |
|---|---|---|
| **COA** | Clinical Outcome Assessment | FDA umbrella term; four types below. Sits between survival outcomes (no judgment needed) and biomarkers (objective but indirect) |
| **PRO / PROM** | Patient-Reported Outcome (Measure) | Reported by the patient without interpretation (e.g., post-surgical VAS pain, OHIP-14, denture satisfaction) |
| **ClinRO** | Clinician-Reported Outcome | Needs clinical judgment — reading, rating (Pink/White Esthetic Score, IDRA) or global assessment; cause-specific loss (e.g., implant loss due to peri-implantitis) becomes a ClinRO |
| **ObsRO** | Observer-Reported Outcome | Reported by a non-clinician observer |
| **PerfO** | Performance Outcome | Measured task performance (e.g., masticatory performance test) |
| **Surrogate / biomarker** | Radiographic bone level, 3D ridge change | Objective but indirect; do not equate with patient benefit |
| **Endpoint** | An outcome with prespecified timing, hypothesis-driven analysis and patient-interpretable results | An outcome is not an endpoint until these are fixed in advance |
| **COSMIN** | COnsensus-based Standards for the selection of health Measurement INstruments | Grades measurement properties; Saleh 2026 proposes "mandatory" consensus outcomes only when patient relevance is shown and the tool meets COSMIN |

## Six Most Common Misuses (Red Flags When Reading Papers)

Darrigo 2024 catalogs the recurring biostatistics mistakes in the dental literature; the six below are the subset a clinician meets most often when reading implant, perio, and endo papers.

1. **OR interpreted as RR for common outcomes.** When outcome prevalence > 10% (peri-implant mucositis, MBL > threshold, marginal bone loss events), OR overstates RR. Convert via OR = RR × [(1 − p₀) / (1 − p₁)] or insist on RR/risk difference reporting.
2. **p < 0.05 conflated with clinical significance.** Large cohorts detect trivial differences as statistically significant. Always inspect effect size and its CI.
3. **CI width ignored.** A "significant" result with a CI spanning from trivial to huge effect carries weak information. Point estimates without CI context are misleading.
4. **SD vs SE confusion.** Figure error bars frequently default to SE because they look tighter. Check captions and recompute spread if needed.
5. **ITT vs PP discrepancy ignored.** When ITT and PP results diverge, non-adherence or dropout is likely outcome-related, undermining causal inference. Both should be reported and reconciled.
6. **Non-significance read as "no effect".** An underpowered negative study is absence of evidence, not evidence of absence (Singh 2026). Ask whether the study was powered for the difference that matters (the MID), not just whether p crossed 0.05.

## Related Pages

- [[overviews/study-design-primer-dental-research]] — 설계 유형 정의·근거 위계·편향 분류 (약자보다 먼저 읽을 입문 가이드)
- [[overviews/critical-appraisal-checklists-dental]] — 디자인별 7문항 체크리스트·GRADE·임상 임계값
- [[overviews/evidence-appraisal-toolkit]] — 5축 통계 도구상자 (I²·OR/RR/HR 수식·검정 선택·흔한 오류)
- [[evidence-appraisal/flechner-2011-pvalues-confidence-intervals-number-needed]] — p-values, CIs, NNT primer
- [[evidence-appraisal/monaghan-2021-odds-ratios-relative-risk-absolute]] — OR vs RR vs ARR for clinicians
- [[evidence-appraisal/barraclough-2011-hazard-ratios-clinicians-biostatistics-primer]] — HR interpretation
- [[evidence-appraisal/darrigo-2024-common-mistakes-biostatistics]] — common biostatistics mistakes
- [[evidence-appraisal/shin-wj-2015-systematic-review-meta-analysis-introduction]] — SR/MA methodology
- [[evidence-appraisal/shin-ih-2009-meta-analysis-critical-interpretation]] — critical interpretation of meta-analyses
- [[evidence-appraisal/nam-2012-statistical-methods-medical-studies]] — statistical methods overview
- [[evidence-appraisal/kiriakou-2014-evidence-based-dentistry-skills-interpret]] — EBD critical appraisal skills
- [[evidence-appraisal/anonymous-nd-systematic-review-critical-appraisal-worksheet]] — SR appraisal checklist
- [[evidence-appraisal/habibzadeh-2024-reinterpretation-results-randomized-clinical-trials]] — 22,500 Cochrane RCTs re-judged at 0.05 / 0.005 / flexible thresholds
- [[evidence-appraisal/singh-2026-is-your-research-statistically-significant]] — statistical vs clinical significance in both directions; six-point interpretive checklist
- [[evidence-appraisal/fisher-exact-test-p-value-interpretation]] — reading a Fisher's exact p-value in a 2×2 dental table
- [[evidence-appraisal/al-abedalla-2022-unusual-findings-trials-evaluating-adjuncts]] — CONSORT audit and timeline-consistency test for a suspicious trial cluster
- [[evidence-appraisal/saleh-2026-clinical-outcome-assessments-implant-research]] — outcomes vs outcome assessments vs endpoints; COA types
- [[drug/analgesics/miroshnychenko-2023-corticosteroids-third-molar-acute-pain-sr-ma]] — worked example of a significant effect below the MID
