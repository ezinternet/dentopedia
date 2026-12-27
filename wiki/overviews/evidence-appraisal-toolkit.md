---
title: "Evidence Appraisal Toolkit for the Clinical Dentist"
authors: synthesis (llm-wiki)
year: 2026
date: 2026-05-22
doi: null
source: synthesis
category: overviews
evidence_level: synthesis
tags: [evidence-appraisal, ebm, ebd, biostatistics, sr-ma-methodology, critical-appraisal, overview]
---

# Evidence Appraisal Toolkit for the Clinical Dentist

## 한국어 핵심요약

> [!summary] 한국어 핵심요약
> - 핵심 목적: 임상 치과의사가 체계적문헌고찰+메타분석 (Systematic Review + Meta-Analysis, SR+MA)·무작위대조시험 (Randomized Controlled Trial, RCT)·관찰연구를 비판적으로 읽기 위한 5축(SR/MA 방법론·효과측정치·검정 선택·약자 빠른참조·흔한 오류) 도구상자다.
> - 동기: wiki의 800+ 임상 paper 대부분이 SR+MA/RCT/후향 코호트이므로, 그 결론을 무비판 인용하지 않는 living-document 원칙의 운영적 backbone.
> - 축 1 핵심 룰: 이질성 I²<25%면 pooling 의미 있음, I²>75%면 pooled effect는 거의 무의미해 subgroup·메타회귀로 가야 한다.
> - 출판편향: funnel plot 비대칭 + Egger p<0.10이면 출판편향(소규모연구 효과) 의심 — SR이 PROSPERO 등록·a priori PICO·독립 reviewer 2인을 다 갖췄다고 가정 말고 Methods를 직접 확인.
> - 축 2 효과측정치 → 디자인 매핑: RCT(binary)는 상대위험 (Relative Risk, RR)·절대위험감소 (Absolute Risk Reduction, ARR)·치료필요수 (Number Needed to Treat, NNT), time-to-event는 위험비 (Hazard Ratio, HR)·Kaplan-Meier, 환자-대조군은 교차비 (Odds Ratio, OR)만 가능.
> - 환자 상담 룰: OR/HR 효과는 ARR 또는 NNT로 변환해 설명 — "실패위험 HR 2.5"가 아니라 "흡연자 100명당 약 7명 더 실패".
> - 축 3 검정 선택: 연속+2군 독립은 t-test/Mann-Whitney, paired는 paired t/Wilcoxon, ≥3군은 ANOVA/Kruskal-Wallis, binary 2×2는 chi-square/Fisher, time-to-event는 log-rank — 치과 최빈 미스는 한 환자의 양측 임플란트를 독립표본처럼 t-test로 비교(paired·mixed model 필요).
> - 축 5 흔한 오류 7가지: p>0.05를 "효과 없음"으로 해석, HR을 예후 정확도로 오해, subgroup hunting, 상관≠인과, 교란변수vs매개변수 혼동(over-adjustment), 연속변수 조기 이분화, 불멸시간편향(immortal time bias, 조기부하 vs 지연부하 후향비교).
> - 임상 체크리스트: confidence tag → I² → PRISMA/a priori protocol → 효과측정치가 맥락에 맞나 → CI를 점추정치와 함께 → subgroup이 pre-specified인가 → adjusted model에 매개변수가 들어가 있지 않은가 순.
> - 카테고리 신설 근거: 9편 모두 EBM·biostatistics 방법론 paper로 기존 23 카테고리(method/procedure 기반)에 안 맞아, 비판적 평가 자체를 method로 보고 evidence-appraisal 신설.
> - Caveat: 외부 9편 중 7편이 narrative-review/tutorial이라 individual confidence는 낮으나 다루는 원리는 Cochrane Handbook·BMJ Best Practice 표준에 합치 — 실전 사례로 Insadol 한국 임상시험 통계 타당성 비판(Choi 2015)이 "표준 처방 ≠ 근거 충분"을 시연한다.
> - **(2026-07-12 추가) Study-type별 읽기 순서**: 기존 5축은 개념 축이었으나, 실전에선 "논문을 열자마자 어디부터 보는가"가 study-type(RCT/관찰연구/SR+MA)마다 다르다 — RCT는 무작위배정·배정은닉·ITT·CONSORT, 관찰연구는 교란보정·군집처리·immortal time bias, SR+MA는 forest plot을 abstract보다 먼저 본다. 상세는 본문 새 절 참조.

## Three-line Summary

Synthesis toolkit integrating 10 papers into five axes — SR/MA methodology, effect measures, statistical-test selection, common errors, and an abbreviation quick-reference — for the clinical dentist critically reading SR+MA, RCT, and observational studies.

Core thesis: most of the wiki's 800+ clinical papers are SR+MA/RCT/retrospective cohorts; the operational check is I² heterogeneity, PRISMA/a-priori protocol, whether the effect measure fits the design, and pre-specified subgroups; translate OR/HR into ARR/NNT for patient counseling.

Seven recurring errors include treating p>0.05 as "no effect," subgroup hunting, correlation≠causation, over-adjustment bias, early dichotomization of continuous variables, and immortal-time bias in retrospective loading-timing studies.

## 세줄요약

임상 치과의사가 SR+MA·RCT·관찰연구를 비판적으로 읽기 위한 5축(SR/MA 방법론·효과측정치·검정 선택·흔한 오류·약자 빠른참조) 도구상자 — 10편(한국어 2·영어 6·worksheet 1·내부 synthesis 1) 통합.

핵심 점검 순서: I² > 75%면 pooled effect 신뢰 보류; PRISMA·a priori protocol 확인; 효과측정치가 디자인에 맞는지; 사전지정 subgroup 여부; OR/HR → ARR/NNT로 환자 상담.

빈출 오류 7가지(p>0.05 = 효과없음 오해, subgroup hunting, 상관≠인과, over-adjustment, 연속변수 조기 이분화, immortal-time bias 등)가 임플란트·근관 retrospective 자료에서 반복 출현한다.

## 왜 이 overview인가
llm-wiki의 800+ 임상 paper 대부분이 SR+MA / RCT / retrospective cohort. 이 페이지들의 결론을 비판 없이 인용하면 안 된다는 게 우리의 wiki-living-document 원칙(memory file). 이 overview는 그 비판의 도구상자다.

9편 모두 narrative-review/educational tutorial이라 individual confidence는 낮지만, 4축으로 묶었을 때 임상 통계 reading의 standard reference 역할.

## 5축 구조

### 축 1 — SR/MA 방법론 (어떻게 종합되는가)
- [[evidence-appraisal/shin-ih-2009-meta-analysis-critical-interpretation]] — 한국어 강의, MA 개념·전제·heterogeneity·publication bias 입문.
- [[evidence-appraisal/shin-wj-2015-systematic-review-meta-analysis-introduction]] — 한국어 저널 paper, SR/MA full pipeline (PRISMA 2009 기준): 검색·선정·질평가·effect size·I²·고정/랜덤·funnel/Egger.
- [[evidence-appraisal/kiriakou-2014-evidence-based-dentistry-skills-interpret]] — 치과의사 대상 EBD 5단계 + RCT/SR critical appraisal.
- [[evidence-appraisal/anonymous-nd-systematic-review-critical-appraisal-worksheet]] — 4쪽 SR 체크리스트 (출처 미상, 인용 불가, 학습용).

**핵심 룰**:
- I² < 25%: pooling 의미 있음. I² > 75%: pooled effect는 거의 무의미, subgroup·meta-regression으로 가야 한다.
- funnel plot 비대칭 + Egger p<0.10 → publication bias 의심, small-study effect.
- SR이 한 편 있다고 PROSPERO 등록 / a priori PICO / 독립 reviewer 2인 / 위험편향평가가 다 있다고 가정하지 말 것. Methods 섹션을 직접 확인.

### 축 2 — 효과측정치 (숫자가 무엇을 말하는가)
- [[evidence-appraisal/flechner-2011-pvalues-confidence-intervals-number-needed]] — p-value, 95% CI, NNT.
- [[evidence-appraisal/habibzadeh-2024-reinterpretation-results-randomized-clinical-trials]] — **p 문턱값은 고정 상수가 아니다**: Cochrane 22,500 RCT 재분석에서 p<0.05 유의 28.5% → p<0.005로 낮추면 14.2%, 1종·2종 오류 가중합을 최소화하는 유연 문턱(α≤0.05·power≥80% 제약)에선 9.9% — 통상 "유의"한 RCT의 약 2/3가 비유의로 바뀜. 문턱을 낮추면 위양성은 줄지만 위음성이 늘어 가상 RCT에서는 0.005의 가중 오류가 0.05보다 컸다. 최적 문턱은 군별 분산이 있어야 정해지는데 이는 사후에만 알 수 있어 미리 고정 불가 → 저자는 베이지안 접근을 주장 (t-test·등분산 가정 한정).
- [[evidence-appraisal/monaghan-2021-odds-ratios-relative-risk-absolute]] — OR, RR, AR, NNT.
- [[evidence-appraisal/barraclough-2011-hazard-ratios-clinicians-biostatistics-primer]] — HR, KM curve, proportional hazards.

**연구 디자인 → 적절한 측정치**:

| 디자인 | 자연스러운 측정치 | 주의 |
|---|---|---|
| RCT (binary outcome) | RR, ARR, NNT | OR도 사용되지만 baseline risk > 10%면 OR이 RR 과대평가 |
| RCT (continuous outcome) | mean difference (MD), SMD | unit이 다를 때만 SMD |
| Cohort (binary, fixed follow-up) | RR, ARR, NNT | |
| Cohort (time-to-event) | HR, KM survival, RMST | PH 가정 위반 시 HR 단독 해석 금지 |
| Case-control | OR | RR/AR 직접 추정 불가 |
| Cross-sectional (prevalence) | PR, OR | 인과 추론 약함 |

**환자 상담 룰**: OR/HR로 보고된 효과는 절대위험감소 (ARR) 또는 NNT로 변환해서 설명. "임플란트 실패 위험 HR 2.5"가 아니라 "100명 흡연자 임플란트 식립 시 비흡연자보다 약 7명 더 실패".

### 축 3 — 검정 선택 (어느 test가 옳은가)
- [[evidence-appraisal/nam-2012-statistical-methods-medical-studies]] — 한국어 검정 선택 flowchart.
- [[evidence-appraisal/fisher-exact-test-p-value-interpretation]] — **spoke**: 2×2 피셔 정확검정의 p값을 읽는 법 (p = 0.05의 정확한 의미·문턱 근처·단측/양측·기대빈도 <5·사건 수 부족 시 CI). 이 축의 한 줄("binary 2×2 → chi-square/Fisher")을 해석까지 확장.

**flowchart 요약**:
- 종속변수 연속 + 두 군 독립 → t-test (정규분포) / Mann-Whitney U (비모수).
- 종속변수 연속 + 두 군 paired → paired t-test / Wilcoxon signed-rank.
- 종속변수 연속 + 3군 이상 → ANOVA (one-way / repeated measures) / Kruskal-Wallis.
- 종속변수 binary + 2×2 → chi-square / Fisher's exact (기대빈도 <5).
- 종속변수 binary + paired → McNemar.
- 종속변수 time-to-event + 2군 비교 → log-rank.
- 다변수 보정 → linear (continuous) / logistic (binary) / Cox (time-to-event) regression.

치과 retrospective 자료에서 가장 흔한 미스: 같은 환자의 양측 implant를 독립 표본처럼 t-test로 비교 (paired 또는 mixed model 필요).

### 축 4 — 빠른 참조 (약자·정의 사전)
- [[overviews/statistical-abbreviations-cheatsheet]] — 2026-05-23 신설 synthesis cheatsheet: descriptive·inferential·effect size·diagnostic accuracy·meta-analysis·regression·survival·agreement·trial set 9개 카테고리 약자 + 5대 오용 패턴(OR↔RR, p<0.05=임상유의, CI 폭, SD↔SE, ITT↔PP).

**용도 분기**:
- 축 1~3·5의 paper들이 *왜 그렇게 작동하는가*를 설명한다면, cheatsheet는 paper를 읽다가 막힌 약자를 *지금 즉시* 찾기 위한 인덱스.
- ISQ 측정 reliability(Bland-Altman·ICC), 임플란트 생존(HR·KM·log-rank), EAL 진단 정확도(Sn·Sp·LR+) 같은 도메인별 빈출 약자가 카테고리화되어 있어 wiki 다른 페이지에서 wikilink로 즉시 진입 가능.
- GRADE·PRISMA 2020·RoB 2·ROBINS-I 항목 포함 — 기존 toolkit이 본격 다루지 않던 post-2015 평가 도구를 부분적으로 메움.

### 축 5 — 흔한 오류 (논문이 거짓말하는 방식)
- [[evidence-appraisal/darrigo-2024-common-mistakes-biostatistics]] — 10대 biostatistics 오류, 2024년 현재 정리판.

**치과 paper에서 자주 보이는 오류 7가지**:
1. **p > 0.05를 "효과 없음"으로 해석** — power가 약해서 못 잡았을 가능성 무시. 반대 방향도 같은 오류다: p가 0.05 바로 아래인 소표본 RCT 결과를 확정 효과로 읽는 것 — 문턱을 0.005나 오류 최적화 기준으로 바꾸면 통상 유의 RCT의 약 2/3가 비유의가 된다 (Habibzadeh 2024). p값 하나로 판정하지 말고 CI 폭·표본 크기를 같이 볼 것.
2. **HR을 예후 정확도로 오해** — HR은 두 군의 비교이지, 어느 환자가 실패할지를 알려주지 않는다.
3. **Subgroup hunting** — pre-specified가 아닌 subgroup 유의성은 hypothesis-generating일 뿐.
4. **상관 ≠ 인과** — retrospective cohort에서 시간 역전·confounding 확인.
5. **Confounder vs mediator 혼동** — 흡연-임플란트 연구에서 "plaque level로 보정"하면 흡연의 진참 효과가 약하게 추정됨 (over-adjustment).
6. **변수 조기 dichotomization** — ISQ 70 cutoff처럼 연속 변수를 binary로 자르면 information 손실.
7. **Immortal time bias** — "조기 부하군 vs 지연 부하군" retrospective 비교에서 조기 부하 전에 실패한 환자가 잘못 분류됨.

## Study-type별 읽기 순서 — 급소 우선순위 (2026-07-12 추가)

축 1~5는 *어떤 개념을 알아야 하는가*를 다루지만, 실전에서는 논문을 열자마자 "이 study-type이면 Methods 어디부터 봐야 하나"가 먼저 필요하다. 아래는 study-type 3종(RCT·관찰연구·SR+MA)별 "먼저 볼 곳"과 "핵심 함정"을 이 toolkit의 기존 축 위에 재배열한 표다.

| Study type | 먼저 볼 곳 (Methods) | 핵심 함정 | wiki 근거 |
|---|---|---|---|
| RCT | randomization 방법·allocation concealment·blinding·ITT 분석 여부 | CONSORT 미준수 논문의 과장된 효과크기; 선언된 추적기간 vs 실제 연구기간 불일치 | [[evidence-appraisal/kiriakou-2014-evidence-based-dentistry-skills-interpret]] (RCT 체크리스트: 무작위배정·배정은닉·맹검·ITT·추적완전성); [[evidence-appraisal/al-abedalla-2022-unusual-findings-trials-evaluating-adjuncts]] (CONSORT 감사 + timeline-consistency test: 실제기간 X vs 선언된 추적기간 Y, X=Y면 비현실적); [[evidence-appraisal/choi-2015-statistical-validity-insadol-clinical-effectiveness]] (실패 사례: 무작위배정 실패 1/4, 부적절 통계검정 3/4) |
| 관찰연구 (Cohort/Case-control) | 교란변수 보정 목록·군집(clustering) 처리 여부·(cohort) 추적탈락률 | Immortal time bias; confounder-mediator 혼동(over/under-adjustment); 연속변수 조기 이분화; events-per-variable 부족 시 방법이 좋아도 CI가 두 자릿수로 넓어짐 | [[evidence-appraisal/darrigo-2024-common-mistakes-biostatistics]] (immortal time bias, confounder vs mediator, 조기 dichotomization); [[evidence-appraisal/isq-survival-andersson-vs-roccuzzo-clustering-appraisal]] (군집 무시·비보정 OR vs 다수준 로지스틱 대조 — 잘한 예도 사건수 부족하면 CI 무의미해지는 실증 사례) |
| SR+MA | forest plot을 먼저, abstract 결론은 나중에 | I²>75%에서 pooling 강행; funnel plot 비대칭 방치(출판편향); subgroup이 사전등록 아닌 사후 hunting | 축 1(SR/MA 방법론) 전체 + 축 5; 세부 7단계 체크리스트는 바로 아래 절 참조 |

**공통 읽기 습관** [미검증]: Abstract의 결론을 먼저 믿지 말고 → Methods에서 위 표의 급소부터 확인 → Figure(forest plot / Kaplan-Meier 곡선)를 직접 본 뒤 → 마지막에 Discussion을 읽는다. Kiriakou 2014의 5단계 EBD 워크플로우(질문 → 근거 합성 → 타당도·적용성 평가 → 적용 → 감사)와 같은 원칙을 study-type별 급소 표로 구체화한 것.

**평가도구 관련 caveat**: RoB 2(RCT)·ROBINS-I(관찰연구)·AMSTAR-2(SR+MA)는 wiki의 다른 다수 SR 페이지(예: `orthodontics/clear-aligner/`, `digital-workflow/`)에서 이미 광범위하게 인용되지만, 이 toolkit 자체의 소스 9편 중에는 이 도구들을 본격 설명하는 논문이 없다 — 기존 Caveats 절의 "PRISMA 2020·GRADE·AMSTAR 2·RoB 2·ROBINS-I는 항목으로만 등장" 한계가 이 절에도 동일하게 적용된다.

## 임상 적용 — wiki 다른 페이지를 읽을 때 체크리스트

이 wiki에서 SR+MA 페이지를 열면 다음 순서로 점검:

1. **Confidence tag** (frontmatter): sr+ma > rct > prospective > retrospective > case-report. 단 sr+ma도 I²·publication bias로 무효화 가능.
2. **I²** (Methods/Results): >75%면 pooled effect 신뢰 보류.
3. **PRISMA 등록 / a priori protocol** 여부.
4. **효과측정치가 맥락과 맞나** (binary outcome RCT인데 HR 보고 → 의심).
5. **CI를 점추정치와 함께 봤나** (p-value만 보지 말 것).
6. **Subgroup 결과는 pre-specified인가**.
7. **Adjusted model에 mediator가 들어가 있지 않은가**.

## 카테고리 신설 근거
9편(외부 paper) 모두 임상 치의학 데이터가 아닌 EBM·biostatistics 방법론 paper. 기존 23개 카테고리 (implants, endodontics, periodontics 등 method/procedure 기반) 어느 곳에도 자연스럽게 들어가지 않음. **CLAUDE.md "Classify by method/procedure" 원칙**에 따라 비판적 평가 자체를 하나의 method로 보고 `evidence-appraisal` 신설. 2026-05-23 추가된 cheatsheet는 동일 카테고리 안의 내부 synthesis page (PDF 없음).

## Caveats
- 외부 paper 9편 중 7편이 narrative-review/educational tutorial. confidence 자체는 sr+ma·RCT 대비 낮음. methodology paper에는 elide할 수 있는 등급. 다만 이들이 다루는 원리 자체는 Cochrane Handbook·BMJ Best Practice 표준에 합치.
- PRISMA 2020·GRADE·AMSTAR 2·RoB 2·ROBINS-I 등 최신 (post-2015) 평가 도구는 D'Arrigo 2024와 cheatsheet에 항목으로만 등장. 본격 ingest 권장 (예: Page 2021 PRISMA 2020 statement, Sterne 2019 RoB 2, Schünemann GRADE handbook).
- cheatsheet는 표준 biostatistics reference에서 추출한 synthesis로, 자체적으로 원문 citation을 보유하지 않음. 동일 정의의 일차 출처가 필요하면 축 1~5의 paper로 역참조.

## Added Evidence (2026-12-23)

Papers that cite this overview but were not yet covered above.

- [[immediate-implant/garcia-sanchez-2022-immediate-vs-delayed-implant-placement-sr-ma]] [sr+ma] — worked example for reading order: the same review answers one question from 6 head-to-head RCTs (survival RR 0.98, 95% CI 0.95–1.01) and another from 53 mixed-design studies. Check which pool a quoted figure comes from.

## Related (cross-category)
- 본 toolkit은 `implants/`, `bone-regeneration/`, `endodontics/`, `sinus-lift/` 등 모든 SR+MA / RCT / cohort 페이지를 읽는 데 기본 도구로 적용.
- `wiki-living-document` 원칙(memory file): 임상 페이지를 무비판적으로 옮기지 않는 원칙의 운영적 backbone.
- [[overviews/study-design-primer-dental-research]] — 설계 유형 정의·근거 위계·6대 편향 분류 (본 toolkit의 전 단계: "이 논문은 무슨 설계인가?")
- [[overviews/critical-appraisal-checklists-dental]] — 디자인별 7문항 체크리스트·GRADE 판독·임상 임계값 (본 toolkit을 체크리스트 형식으로 압축한 실전 워크시트)
- [[overviews/statistical-abbreviations-cheatsheet]] — 통계 약자 9맥락 빠른참조

## Additional Spokes — 실제 임상 데이터 비판적 평가 사례 (2026-05-26 추가)

본 toolkit이 실전에서 어떻게 작동하는지 보여주는 case-level appraisal:

| Spine paper | Evidence | Key finding |
|---|---|---|
| [[evidence-appraisal/choi-2015-statistical-validity-insadol-clinical-effectiveness]] | critical methodological appraisal | **Insadol(옥수수 불검화 정량추출물 = titrated unsaponifiable Zea mays L. fraction)** 한국 임상시험 5편(4편 분석가능) 통계 타당성 비판 — 한국 의료계의 표준 사용 vs 통계적 근거 부족 |
| [[evidence-appraisal/isq-survival-andersson-vs-roccuzzo-clustering-appraisal]] | paired 못한-예/잘한-예 통계 렌즈 | 같은 임플란트-생존 설계 결함을 대조: andersson 2019(745 임플란트/334명)는 **군집 무시·비보정 OR·연속 ISQ 4중 이분화(60/65/70/75)**의 전형, roccuzzo 2022(172/84명, 20년)는 **다수준 로지스틱으로 환자 단위 군집 보정**한 대조군. 대표 OR이 둘 다 두 자릿수 CI를 가로질러(17.9 [2.3–142.9] vs 14.59 [1.30–164.29]) "방법을 잘해도 events-per-variable가 부족하면 효과크기는 신뢰 못 한다"를 시연 |

**임상 함의**: 한국 시장에서 광범위 사용되는 약물도 통계적 평가는 별개. 본 paper는 한국 임상 의사가 "그냥 처방되는" 약물 근거 검증의 실제 사례. [확인]

**오판 패턴**: "한국에서 표준 처방 → 근거 있음" — Choi 2015는 표준 처방과 근거 충분이 별개임을 시연. EBM 원칙 적용은 한국 의료에서도 동일. [확인]

**toolkit 축 연결**: andersson-vs-roccuzzo 렌즈는 축 5 오류 #5(over-adjustment 아님 — 여기선 *under*-adjustment)·#6(연속변수 조기 dichotomization)과 축 3 미스(같은 환자 양측 임플란트를 독립 표본 취급 → 군집)를 한 데이터셋 위에서 "못한 예 vs 잘한 예"로 동시에 보여줘, 본 toolkit의 원리가 실제 임플란트 코호트에서 어떻게 결론을 갈라놓는지의 reference case가 된다. [미검증]

## Related Papers

### 신규 추가 (2026-06)

- [[evidence-appraisal/al-abedalla-2022-unusual-findings-trials-evaluating-adjuncts]] — Methodological quality assessment (CONSORT + trial-registration audit) of 32 RCTs on SRP adjuncts published 2010–2017 by a single research group (GDCR … (sr, 2022)
- [[evidence-appraisal/habibzadeh-2024-reinterpretation-results-randomized-clinical-trials]] — Meta-research (22,500 Cochrane RCTs): significant 28.5% at p<0.05, 14.2% at p<0.005, 9.9% under an error-minimizing flexible threshold; the optimal threshold needs a-posteriori variance, so the author argues for Bayesian methods. (cross-sectional, 2024)
- [[evidence-appraisal/singh-2026-is-your-research-statistically-significant]] — Editorial (J Conserv Dent Endod) arguing that statistical significance does not equal clinical significance … (narrative-review, 2026)

## Clinical Quiz
<!-- quiz_spec -->

**Q1.** SR+MA 논문을 읽었더니 I²=88%이고 pooled effect가 통계적으로 유의했습니다. 이 결론을 이 오버뷰에 근거해 어떻게 해석해야 합니까? *(근거: I² 해석 기준 + 고이질성 처리)*

> **모범답안**: **pooled effect를 액면 그대로 신뢰해선 안 된다.** 이 오버뷰에서 I²>75%면 pooled effect는 "거의 무의미"해져 subgroup 분석·메타회귀로 가야 한다. I²=88%는 포함 연구들 간 이질성이 매우 높다는 의미 — 연구 설계·대상 환자·임상 조건이 너무 달라서 하나의 숫자로 합치는 것이 타당하지 않다. 이 경우 취해야 할 행동: ① pooled OR/RR을 인용하지 말고 "합산이 부적절할 정도로 이질성이 높다"고 명시 ② 저자가 subgroup 분석을 했다면 그것이 **사전 지정(pre-specified)** 인지 확인 — 사후 subgroup hunting은 결론을 신뢰하지 말 것 ③ 개별 study effect를 forest plot에서 직접 읽어 어느 방향인지 파악.

**Q2.** "흡연자의 임플란트 실패 위험이 HR 2.5배"라는 결과를 환자에게 설명해야 합니다. 이 오버뷰에 근거해 환자가 이해하기 쉬운 형태로 변환하세요. *(근거: OR/HR → ARR/NNT 변환 규칙)*

> **모범답안**: 이 오버뷰의 환자 상담 규칙: **OR/HR는 ARR(절대위험감소) 또는 NNT로 변환해 설명**한다. "HR 2.5배"는 상대 위험이라 실제 크기를 느끼기 어렵다. 변환 예시: 비흡연자 기저 실패율이 약 4%라면, 흡연자 추정 실패율은 약 10% — 따라서 ARR(절대 추가 위험)은 약 6%p, NNH(Number Needed to Harm) ≈ 17명. 환자 설명: **"흡연자 약 17명 중 1명이 비흡연자와 비교해 추가로 임플란트를 잃습니다"** — "HR 2.5배"보다 직관적이다. 이 오버뷰는 기저율을 모르면 상대 위험만으로는 임상 의미를 판단할 수 없다는 것을 강조한다.

**Q3.** 후향적 연구에서 "즉시부하 환자가 지연부하보다 MBL이 더 컸다"는 결과를 읽었습니다. 이 오버뷰에서 이 결론의 한계를 설명하는 흔한 오류는 무엇입니까? *(근거: 불멸시간편향 + 교란변수 오류)*

> **모범답안**: 이 오버뷰에서 **불멸시간편향(Immortal Time Bias)** 이 치과 연구에서 가장 흔한 오류 중 하나로 명시돼 있으며, 특히 **즉시부하 vs 지연부하 후향 비교**에서 전형적으로 발생한다. 문제: 즉시부하군에는 조기 실패한 임플란트(3개월 이내)가 포함되지만, 지연부하군은 정의상 3개월을 "생존"한 임플란트만 포함된다 — 그 3개월이 "불멸시간"으로 편향을 만든다. 결과적으로 지연부하군이 인위적으로 더 좋게 보인다. 이 오류가 있는 연구에서 "즉시부하 = 더 나쁜 결과"라는 결론은 신뢰할 수 없다. 올바른 설계는 RCT 또는 적절한 시간 기준선을 맞춘 조정 분석이다.
