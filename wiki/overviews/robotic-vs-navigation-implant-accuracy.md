---
title: "Overview: Robotic vs Dynamic Navigation vs Static Guide — Implant Placement Accuracy"
type: synthesis
category: overviews
date: 2026-06-07
evidence_level: synthesis
source_papers:
  - wiki/digital-workflow/yu-2025-autonomous-robotic-versus-dynamic-navigation.md
  - wiki/digital-workflow/wei-2025-autonomous-robotic-surgery-dynamic-navigation.md
  - wiki/digital-workflow/chen-2025-robot-assisted-dynamic-navigation-accuracy.md
  - wiki/digital-workflow/wu-2024-autonomous-dental-implant-robotic-accuracy.md
  - wiki/digital-workflow/schiavon-2025-computer-assisted-immediate-implant-accuracy-nma.md
  - wiki/digital-workflow/mehta-2025-accuracy-assessment-robot-assisted-dental.md
  - wiki/digital-workflow/shirani-2026-computer-assisted-vs-freehand-implant-placement-sr-ma.md
tags: [robotic-surgery, dynamic-navigation, CAIS, implant-accuracy, synthesis]
---

# Overview: Robotic vs Dynamic Navigation vs Static Guide — Implant Placement Accuracy

## 한국어 핵심요약

> [!summary] 한국어 핵심요약
> - 임플란트 식립 정확도 비교 종합 — 자율 로봇(robotic, r-CAIS) vs 동적 내비게이션(dynamic navigation, d-CAIS) vs 정적 가이드(static guide), 5편.
> - 핵심 질문 전환: "로봇이 더 정확한가?"가 아니라 "정확도의 *어느 성분*이 개선되며, 그것이 로봇 덕인가 추적 파이프라인 덕인가?"
> - 결론 한 줄: 로봇은 각도 편차(angular deviation)를 일관되게 줄이나, 동일 추적장치로 통제하면 선형(플랫폼·첨부) 편차 우위는 비유의해지고 시술시간만 길어짐.
> - 비통제 비교(Yu 2025, prospective n=135): 로봇이 세 편차 지표를 모두 약 절반으로(각도 1.62° vs 3.61°, p<0.001).
> - 추적장치를 양 군에 동일화한 유일한 RCT(Wei 2025, n=40): 로봇의 재현 가능한 이점은 각도 통제뿐(1.01° vs 1.78°, p<0.01), 관상·첨부 선형 편차는 통계적으로 동등(NS).
> - 반자율 로봇(Chen 2025, retrospective n=57): 반대 양상 — 선형 이득은 있으나(p<0.001) 각도 이득은 없음(NS) → 술자가 부분적으로 loop에 남으면 각도 이득을 잃음.
> - 해석[미검증]: 로봇은 손떨림·drift(각도)를 제거하나 내비게이션과 동일한 registration·tracking 오차 예산(선형)을 물려받음.
> - 임상 결정점: ①각도가 critical한 케이스(다수 임플란트 평행성·좁은 치근간·보철 주도 각도)→로봇이 가장 명확·재현 가능한 이점[확인] ②단순 단일 부위→동적 내비가 선형 정확도 동등하면서 더 빠름 ③벤더 정확도 주장은 동일 추적장치 비교를 요구[확인, Wei RCT] ④로봇 자율 수준을 필요한 정확도 성분에 맞출 것.
> - Gap: 편차 차이를 골유착·MBL·보철 적합·생존 등 hard outcome에 연결한 데이터 없음, RCT n 작음·단일치 중심·학습곡선 미분리·비용효과 분석 없음, 복잡/full-arch·즉시식립 로봇 정확도 미연구.
> - **정확도와 임상 결과는 별개 (2026-12-23 추가)**: RCT 9편 메타분석(Shirani 2026)에서 컴퓨터 유도 식립과 자유손 식립은 변연골 소실·생존율(둘 다 98% 초과)에 유의차가 없었다.

## Three-line Summary

Synthesis of 5 papers (1 RCT, 3 prospective/retrospective comparisons, 1 SR+NMA) on autonomous robotic vs dynamic navigation vs static guide implant placement accuracy.

Autonomous robots reliably reduce angular deviation vs dynamic navigation (Yu 2025 prospective: 1.62° vs 3.61°, p<0.001; Wei 2025 RCT: 1.01° vs 1.78°, p<0.01), but when the optical tracking system is held constant across arms, the linear (coronal and apical) deviation advantage shrinks to non-significant — the robot's reproducible benefit is angular control, not linear accuracy.

Robot-assisted placement should be reserved for angular-critical cases (multi-implant parallelism, tight inter-radicular spaces, prosthetically driven angulation); for single straightforward sites, dynamic navigation matches the robot on linear accuracy and is faster — and all vendor accuracy claims should be evaluated with same-tracker comparisons.

## 세줄요약

5편 종합 (RCT 1, 전향적/후향적 비교 3, SR+NMA 1) — 자율 임플란트 로봇(r-CAIS), 동적내비게이션(d-CAIS), 정적 가이드의 식립 정확도 비교.

자율 로봇은 각도 편차(Angular Deviation)를 일관되게 줄이나(Yu 2025: 1.62° vs 3.61°, p<0.001; Wei 2025 RCT: 1.01° vs 1.78°, p<0.01), 추적장치를 양 군에 동일화하면 선형(관상·첨부) 편차 우위는 비유의해짐 — 로봇의 재현 가능한 이점은 각도 통제이며 선형 정확도는 아니다.

각도가 결정적인 케이스(다수 임플란트 평행성·좁은 치근간·보철 주도 각도)에서 로봇이 가장 명확한 이점이 있으며, 단순 단일 부위는 동적 내비가 선형 정확도 동등·더 빠름; 벤더 정확도 주장은 반드시 동일 추적장치 비교 근거를 요구해야 한다.

## Thesis
The clinical question is not "is the robot more accurate?" but "*which* component of accuracy improves, and is the improvement attributable to the robot or to its tracking pipeline?" Non-randomized comparisons (Yu 2025) show the robot roughly halving all three deviation metrics. But the one RCT that equalises the optical tracker across arms (Wei 2025) finds the robot's reliable, reproducible benefit is **angular control** — coronal and apical deviations become statistically equivalent to dynamic navigation. A semi-autonomous robot (Chen 2025) shows the opposite emphasis (linear gain, no angular gain), consistent with the operator remaining partly in the loop. Robots also impose longer surgical time. Net: robots are an angular-stability tool, not a blanket accuracy upgrade, and much of the apparent linear advantage in uncontrolled studies reflects tracking/operator confounding.

[미검증] The most defensible reading is that the robot removes hand tremor/drift (angular) but inherits the same registration and tracking error budget as navigation (linear). Where pre-existing static-guide accuracy already suffices, robotic angular gain may not change clinical outcomes.

## Evidence Map

| Paper | Design | n (implants) | Comparison | Angular (robot vs nav) | Linear |
|---|---|---|---|---|---|
| Yu 2025 | prospective | 135 | r-CAIS vs d-CAIS | 1.62° vs 3.61° (p<0.001) | platform 0.50 vs 1.12; apex 0.58 vs 1.36 mm (both p<0.001) |
| Wei 2025 | RCT | 40 | AR vs DN, same tracker | 1.01° vs 1.78° (p<0.01) | coronal & apical NS |
| Chen 2025 | retrospective | 57 | sa-RASS vs DNS | 3.07° vs 3.71° (NS) | platform 0.91 vs 1.26; apex 1.06 vs 1.51 mm (p<0.001) |
| Wu 2024 | prospective single-arm | 86 | robot only | 2.56° (no comparator) | coronal 0.61; apical 0.79 mm |
| Schiavon 2025 | SR+NMA | 338 | static/dynamic CAIS vs freehand | CAIS > freehand on angle; cervical: dynamic only | no significant difference between CAIS types, immediate placement |
| **Nava 2026** | **SR+NMA (IIP-specific)** | **780 (IIP)** | **FH/HG/FG-sCAIS/dCAIS/rCAIS** | rCAIS −3.36°, dCAIS −2.66° vs FH | rCAIS −1.43mm apex; rCAIS vs dCAIS platform/apex NS; CINeMA LOW certainty |

## Clinical Decision Points
- **Angular-critical cases** (parallelism in multi-implant, tight inter-radicular, prosthetically driven angulation): autonomous robot offers the clearest, most reproducible benefit. [확인]
- **Single straightforward sites**: dynamic navigation matches the robot on linear accuracy and is faster; robot's marginal angular gain may not justify added time/cost. [미검증]
- **Interpreting vendor accuracy claims**: demand same-tracker comparisons. Cross-system deviation gaps overstate the robot effect. [확인, Wei RCT]
- **Semi-autonomous vs fully autonomous**: keeping the operator in the loop trades away angular gain — match robot autonomy level to the accuracy component you need.

## IIP-Specific NMA (Nava 2026) — 즉시식립 context 보완

[[digital-workflow/nava-2026-guided-surgery-immediate-implant-accuracy-nma]] (Clin Oral Implants Res 2026, SR+NMA, 18연구·780 IIP)는 **즉시식립 한정** guided surgery NMA로, 이 overview의 healed-ridge 중심 근거와 context가 다르다.

핵심 결과 (발치와 즉시식립 특이적):
- **모든 guided 프로토콜이 freehand 대비 각도·플랫폼·첨부 편차 유의 감소** — "guided > FH"는 IIP에서도 강력히 유지됨. 발치와의 빈 공간이 FH 드릴을 최소저항 경로로 유도하므로 IIP일수록 guided 이득이 더 크다.
- 순위: rCAIS > dCAIS > FG-sCAIS > HG-sCAIS > FH (angular/apex 기준)
- rCAIS vs dCAIS: 플랫폼·첨부 편차 통계적 유의차 없음 → robotic 우위는 IIP에서도 잠정적
- RCT-only 민감도분석에서 guided 간 차이 불명확, rCAIS 제외 → CINeMA LOW certainty

[미검증]: 둘 다 즉시식립 NMA인 Schiavon 2025와 Nava 2026은 guided가 FH보다 각도 편차가 작다는 데 일치한다. 로봇은 Nava 2026만 다루므로 robotic이 dynamic보다 낫다는 결론은 잠정적이다. IIP에서 freehand를 피해야 하는 추가 근거가 Nava 2026으로 생겼다.

## Added Evidence (2026-12-23)

Papers that cite this overview but were not yet covered above.

- [[digital-workflow/mehta-2025-accuracy-assessment-robot-assisted-dental]] [sr+ma] — umbrella review of 8 reviews (5130 implants): robots had lower apical and angular deviation, and the pooled coronal estimate also favoured them (SMD −0.97), though individual reviews were mixed. This partly conflicts with the "angular advantage only" conclusion; comparators and automation levels vary.
- [[digital-workflow/shirani-2026-computer-assisted-vs-freehand-implant-placement-sr-ma]] [sr+ma, abstract-only] — meta-analysis of 9 RCTs (1,242 implants): computer-assisted and freehand placement did not differ in marginal bone loss or survival (>98% in both). Accuracy gains have not translated into survival gains.

## Gaps & Future Research
- No data linking deviation differences to hard outcomes (osseointegration, MBL, prosthetic fit, survival).
- Small RCT n; single-tooth focus; learning-curve not isolated; no cost-effectiveness.
- IIP-specific robotic accuracy: Nava 2026이 NMA를 제공했으나 rCAIS RCT 없어 certainty LOW — IIP+robot RCT 필요.

## Related Papers
- [[digital-workflow/yu-2025-autonomous-robotic-versus-dynamic-navigation]] — robot vs nav, largest deviation gap
- [[digital-workflow/wei-2025-autonomous-robotic-surgery-dynamic-navigation]] — RCT, same-tracker control narrows benefit to angular
- [[digital-workflow/chen-2025-robot-assisted-dynamic-navigation-accuracy]] — semi-autonomous robot, linear gain only
- [[digital-workflow/wu-2024-autonomous-dental-implant-robotic-accuracy]] — robot absolute accuracy benchmark
- [[digital-workflow/schiavon-2025-computer-assisted-immediate-implant-accuracy-nma]] — CAIS-vs-freehand NMA backbone
- [[overviews/digital-workflow-decision-ladder]] — broader digital workflow framework

<!-- thesis-reviewed: 2026-10-30 -->
