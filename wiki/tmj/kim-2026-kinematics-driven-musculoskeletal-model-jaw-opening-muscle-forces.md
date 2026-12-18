---
title: "A Proof-of-Concept Computational Workflow for Model-Based Estimation of Temporomandibular Joint Loading During Mandibular Movement Using a Kinematics-Driven Generic Musculoskeletal Model"
authors: Kim W-H, Kim B, Lim D, Han D-W
year: 2026
date: 2026-12-08
doi: 10.34133/csbj.0265
category: [tmj]
source_collection: pubmed-text
full_text: true
pmid: "43156881"
pmcid: PMC13845131
source_url: https://pmc.ncbi.nlm.nih.gov/articles/PMC13845131/
text_path: /Users/oracleneo/llm-wiki/papers/kim-2026-kinematics-driven-musculoskeletal-model-jaw-opening-muscle-forces.txt
text_filename: kim-2026-kinematics-driven-musculoskeletal-model-jaw-opening-muscle-forces.txt
source: kim-2026-kinematics-driven-musculoskeletal-model-jaw-opening-muscle-forces.md
evidence_level: in-vivo
tags: [TMJ, jaw-opening, lateral-pterygoid, musculoskeletal-model, inverse-dynamics, AnyBody, motion-capture, masticatory-muscles, hypothesis-generating]
relations:
  - type: extends
    target: tuz-2022-suprahyoid-muscles-mouth-opening-inverse-dynamic-model
---

## Three-line Summary

Proof-of-concept computational study (Korea): jaw kinematics from 5 asymptomatic young women (self-reported; 3D motion capture with 3D-printed intraoral mouthpiece markers, plus bilateral masseter-region surface EMG) drove an unscaled generic AnyBody mandible/TMJ musculoskeletal model by inverse dynamics; kinematics were obtained in all 5, inverse dynamics ran in 4 (P3 model error), and detailed force results were kept for one participant (P1) only after a post hoc spike-based quality rule excluded P2, P4 and P5.

In P1 the right-TMJ model resultant force averaged 79.11 N (peak 133.83 N) in self-estimated submaximal opening, 22.48 N in lateral excursion and 5.06 N in protrusion-retrusion; the superior head of the lateral pterygoid had the largest normalized force share in all three tasks (50.28% in submaximal opening, 32.33% in lateral excursion, 47.74% in protrusion-retrusion), and exploratory masseter waveform scores (CORA) were 0.6009 for P1 and 0.6406 +/- 0.1514 across 24 comparisons in 4 participants.

The authors call the superior-head result an unvalidated model-generated hypothesis (no sensitivity analysis, deep muscle not measured, recruitment criterion not validated for jaw border movements) that diverges from classical intramuscular EMG assigning opening to the inferior head; the CORA scores are not reproducible and the work shows case-level executability only, not cross-participant robustness, physiological validity or clinical utility.

## 세줄요약

개념증명 계산 연구 (한국): 자가보고상 증상 없는 20~30대 여성 5명에서 3D 모션캡처(3D 프린팅 구강내 마우스피스 마커)로 얻은 하악 운동학과 양측 교근부 표면 근전도 (surface EMG)를 스케일링하지 않은 범용 AnyBody 하악/측두하악관절 (Temporomandibular Joint, TMJ) 근골격 모델에 역동역학으로 입력함; 운동학은 5명 전원, 역동역학은 4명(P3 모델 오류)에서 실행됐고 사후 설정한 스파이크 기준으로 P2·P4·P5를 제외해 상세 힘 결과는 P1 1명만 보고함.

P1 우측 TMJ 모델 합력 평균은 자가 추정 부분 개구 79.11 N(최대 133.83 N), 측방 운동 22.48 N, 전후방 운동 5.06 N이었고, 외측익돌근 상두 (superior head of the lateral pterygoid)가 세 과제 모두에서 정규화 근력 비중 최대(부분 개구 50.28%, 측방 32.33%, 전후방 47.74%)였으며, 교근 파형 비교(CORA) 점수는 P1 0.6009, 4명 24건 평균 0.6406 ± 0.1514였음.

저자들은 상두 우세 결과를 검증되지 않은 모델 생성 가설로 규정함(민감도 분석 없음·심부근 미측정·턱 경계운동에 대한 근 동원 기준 미검증)이며 개구를 하두에 귀속한 고전적 근내 근전도 (intramuscular EMG) 문헌과 어긋나고, CORA 점수는 재현 불가로 전체 결과는 사례 수준 실행 가능성일 뿐 참가자 간 견고성·생리적 타당성·임상 유용성은 입증되지 않음.

## Summary

Kim et al. drove the published AnyBody mandible/TMJ model (Andersen et al.), unscaled and built from a 40-year-old man's CT, with jaw kinematics measured in 5 asymptomatic young women using printed intraoral marker mouthpieces and optical tracking. Kinematics were recorded in all 5; inverse dynamics ran in 4 and only P1 passed a post hoc spike-based quality rule, so all force results are single-case. Maximum opening could not be simulated (condylar dislocation in the model), so the force results cover self-estimated submaximal opening, lateral excursion and protrusion-retrusion.

The headline model output is the superior head of the lateral pterygoid carrying the largest normalized force share in every task (50.28% submaximal opening, 32.33% lateral excursion, 47.74% protrusion-retrusion). The authors present it only as a model-generated hypothesis and note it diverges from classical intramuscular EMG, which links opening to the inferior head and the superior head to closing and clenching. For readers using this page: it is not evidence that the superior head drives opening; it is evidence that one unscaled generic model with a gait-derived recruitment criterion produces that output.

## Key Contributions

- Shows an intraoral-scan-based mouthpiece tracking workflow can feed a published AnyBody mandible model, with simultaneous masseter sEMG.
- Documents failure modes openly: P3 model error, spike artifacts in P2/P4/P5, maximum-opening dislocation, left-side overactivation.
- Reports within-task relative muscle-force shares and TMJ resultant forces for one participant, labelled hypothesis-generating.

## Methodology

- 5 women (27-31 y), self-reported asymptomatic, no DC/TMD exam; 8-camera Vicon at 200 Hz; 3 repetitions per task below 1 Hz; submaximal opening self-estimated (SMO/MO 26.72-90.59% across participants).
- AnyBody 7.3.4 inverse dynamics, 24 muscle actuators, FDK TMJ without disc, straight-line Hill muscles, polynomial recruitment (power 3), no scaling.
- Post hoc quality rule (Q3 + 3 x IQR) kept only P1; relative shares normalized within each task.
- Masseter-region sEMG (Delsys, 2,000 Hz) compared with a stored model signal by CORA; settings not recoverable.

## Results

| Right TMJ, P1 (model resultant force) | Mean | Peak |
|---|---|---|
| Submaximal open-close | 79.11 N | 133.83 N |
| Lateral excursion | 22.48 N | 56.32 N |
| Protrusion-retrusion | 5.06 N | 17.36 N |

- Largest normalized muscle-force share = superior head of lateral pterygoid: 50.28% / 32.33% / 47.74% (submaximal opening / lateral excursion / protrusion-retrusion); mean force 62.95 N / 39.20 N / 78.79 N. The two next-largest units per task were 15.58-22.82%; most remaining units were under 5%.
- CORA masseter comparison: 0.6009 (P1), 0.6406 +/- 0.1514 (24 comparisons, 4 participants; range 0.2335-0.8810); explicitly not verification.
- MO 23.33-37.53 mm across participants, below the 49.80 mm clinical reference (mouthpiece effect untested).
- Excluded participants showed force jumps up to 272.4 N per 0.01 s and peaks up to 431.9 N, versus a maximum jump of 37.0 N in P1.

## Limitations

- Superior-head share has no sensitivity analysis, the muscle is not measurable by surface EMG, and the straight-line, unscaled, unvalidated-criterion model may distort pterygoid mechanics; the authors treat it as a hypothesis.
- n = 5 with detailed results for 1 participant chosen post hoc; no generalization to other people, sex, age or patients.
- Not a disc or cartilage stress estimate; left-side outputs unreliable; no reliability or uncertainty analysis; mouthpiece influence unquantified.

## Related Papers

- [[tmj/tuz-2022-suprahyoid-muscles-mouth-opening-inverse-dynamic-model]] — earlier inverse-dynamic opening model (abstract-only) with and without the lateral pterygoid; Kim adds measured per-participant kinematics and per-muscle forces, but neither model is validated in the wiki's held pages. Both are model outputs, so no evidence-weight supersession either way.
- [[tmj/mehl-2025-centers-of-rotation-terminal-hinge-axis-jaw-opening]] — measured in vivo opening kinematics (rotation center, condylar translation); relevant to the translation component the unscaled model overshot at maximum opening.
- [[tmj/murray-2022-lateral-medial-pterygoid-intramuscular-emg-speech-jaw-movement]] — direct intramuscular EMG: inferior lateral pterygoid head leads jaw opening (speech task); a different head and task, so not a direct test of Kim's superior-head prediction.
- [[tmj/antonopoulou-2012-superior-lateral-pterygoid-attachment-variations]] — superior-head attachment variants (condyle vs disc-capsule); the model's unit division and attachment approximation is one of the authors' named caveats.
