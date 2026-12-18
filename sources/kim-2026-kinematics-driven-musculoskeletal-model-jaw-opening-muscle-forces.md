---
title: "A Proof-of-Concept Computational Workflow for Model-Based Estimation of Temporomandibular Joint Loading During Mandibular Movement Using a Kinematics-Driven Generic Musculoskeletal Model"
authors: Kim W-H, Kim B, Lim D, Han D-W
year: 2026
doi: 10.34133/csbj.0265
category: [tmj]
source_collection: pubmed-text
full_text: true
pmid: "43156881"
pmcid: PMC13845131
source_url: https://pmc.ncbi.nlm.nih.gov/articles/PMC13845131/
text_path: /Users/oracleneo/llm-wiki/papers/kim-2026-kinematics-driven-musculoskeletal-model-jaw-opening-muscle-forces.txt
text_filename: kim-2026-kinematics-driven-musculoskeletal-model-jaw-opening-muscle-forces.txt
---

## Why Ingested

Feeds the educational interactive interactives/2026-12-16_mastication-muscles-movement.html, which shows the superior head of the lateral pterygoid as a closing-phase stabilizer; this model-only paper is the one recent source that predicts a *large superior-head share during opening*, so it had to be read against the interactive's claim. The authors themselves present it as an unvalidated hypothesis that diverges from classical intramuscular EMG, so it flags a gap rather than overturning anything. Also a planned overview on masticatory-muscle functional activation. Extends the inverse-dynamic opening model → [[tmj/tuz-2022-suprahyoid-muscles-mouth-opening-inverse-dynamic-model]]

→ [[tmj/tuz-2022-suprahyoid-muscles-mouth-opening-inverse-dynamic-model]]
→ [[tmj/mehl-2025-centers-of-rotation-terminal-hinge-axis-jaw-opening]]
→ [[tmj/murray-2022-lateral-medial-pterygoid-intramuscular-emg-speech-jaw-movement]]
→ [[tmj/antonopoulou-2012-superior-lateral-pterygoid-attachment-variations]]

## Three-line Summary

Proof-of-concept computational study (Korea): jaw kinematics from 5 asymptomatic young women (self-reported; 3D motion capture with 3D-printed intraoral mouthpiece markers, plus bilateral masseter-region surface EMG) drove an unscaled generic AnyBody mandible/TMJ musculoskeletal model by inverse dynamics; kinematics were obtained in all 5, inverse dynamics ran in 4 (P3 model error), and detailed force results were kept for one participant (P1) only after a post hoc spike-based quality rule excluded P2, P4 and P5.

In P1 the right-TMJ model resultant force averaged 79.11 N (peak 133.83 N) in self-estimated submaximal opening, 22.48 N in lateral excursion and 5.06 N in protrusion-retrusion; the superior head of the lateral pterygoid had the largest normalized force share in all three tasks (50.28% in submaximal opening, 32.33% in lateral excursion, 47.74% in protrusion-retrusion), and exploratory masseter waveform scores (CORA) were 0.6009 for P1 and 0.6406 +/- 0.1514 across 24 comparisons in 4 participants.

The authors call the superior-head result an unvalidated model-generated hypothesis (no sensitivity analysis, deep muscle not measured, recruitment criterion not validated for jaw border movements) that diverges from classical intramuscular EMG assigning opening to the inferior head; the CORA scores are not reproducible and the work shows case-level executability only, not cross-participant robustness, physiological validity or clinical utility.

## 세줄요약

개념증명 계산 연구 (한국): 자가보고상 증상 없는 20~30대 여성 5명에서 3D 모션캡처(3D 프린팅 구강내 마우스피스 마커)로 얻은 하악 운동학과 양측 교근부 표면 근전도 (surface EMG)를 스케일링하지 않은 범용 AnyBody 하악/측두하악관절 (Temporomandibular Joint, TMJ) 근골격 모델에 역동역학으로 입력함; 운동학은 5명 전원, 역동역학은 4명(P3 모델 오류)에서 실행됐고 사후 설정한 스파이크 기준으로 P2·P4·P5를 제외해 상세 힘 결과는 P1 1명만 보고함.

P1 우측 TMJ 모델 합력 평균은 자가 추정 부분 개구 79.11 N(최대 133.83 N), 측방 운동 22.48 N, 전후방 운동 5.06 N이었고, 외측익돌근 상두 (superior head of the lateral pterygoid)가 세 과제 모두에서 정규화 근력 비중 최대(부분 개구 50.28%, 측방 32.33%, 전후방 47.74%)였으며, 교근 파형 비교(CORA) 점수는 P1 0.6009, 4명 24건 평균 0.6406 ± 0.1514였음.

저자들은 상두 우세 결과를 검증되지 않은 모델 생성 가설로 규정함(민감도 분석 없음·심부근 미측정·턱 경계운동에 대한 근 동원 기준 미검증)이며 개구를 하두에 귀속한 고전적 근내 근전도 (intramuscular EMG) 문헌과 어긋나고, CORA 점수는 재현 불가로 전체 결과는 사례 수준 실행 가능성일 뿐 참가자 간 견고성·생리적 타당성·임상 유용성은 입증되지 않음.

## 1. Document Information

- **Journal**: Computational and Structural Biotechnology Journal 2026;35(1):0265 (e-pub 2026-12-08)
- **DOI**: 10.34133/csbj.0265 | **PMID**: 43156881 | **PMCID**: PMC13845131
- **Institutions**: Seoul National University Dental Hospital; Sejong University; Pusan National University
- **Ethics**: Sejong University IRB (SUIRB-HR-2021-007); written informed consent
- **Text**: PMC full text (JATS) saved as `papers/` .txt; supplementary Tables S1-S5 and Figs S1-S2 not available in the text (Table S3 left-side values, Table S5 spike counts, Table S4 muscle parameters)

## 2. Key Contributions

- Workflow: intraoral-scan-based 3D-printed maxillary/mandibular mouthpieces with marker plates (50 x 50 x 6 mm, 4 x 6.4 mm reflective markers each) tracked by an 8-camera Vicon system (200 Hz), driving the published AnyBody mandible model (Andersen et al.) by inverse dynamics, with simultaneous bilateral masseter-region surface EMG.
- Adds to the earlier model: custom printed mouthpieces, simultaneous sEMG with exploratory CORA waveform comparison, lateral excursion with separate right/left TMJ outputs, and participant-level reporting of failures.
- The authors state the contribution is methodological and incremental, not a new TMJ formulation.

## 3. Methodology and Architecture

- **Participants**: 5 women aged 27-31 y (28, 27, 31, 31, 31), self-reported no TMD history or current symptoms; no DC/TMD examination, so not clinically screened.
- **Tasks** (3 repetitions each, self-selected pace below 1 Hz): maximum opening, self-estimated submaximal opening, lateral excursion, protrusion-retrusion. Submaximal opening was not calibrated to 50% (no feedback).
- **Model**: AnyBody 7.3.4; skull + mandible, 24 muscle actuators (12 per side), straight-line Hill-type muscles without wrapping, force-dependent kinematics TMJ (ligament + elastic-foundation contact), no disc. Geometry from a CT of a 40-year-old man, **not scaled** to the participants. All 17 markers (9 facial + 4 maxillary + 4 mandibular) solved in a least-squares sense.
- **Redundancy**: polynomial recruitment criterion (power 3) from the original model; the authors note it is borrowed from whole-body/gait work and not validated for jaw border movements.
- **Quality rule** (post hoc, not prespecified): participant retained only if no task-by-joint resultant-force series exceeded Q3 + 3 x IQR; only P1 passed.
- **sEMG**: Delsys Trigno, 2,000 Hz, masseter region; custom Pan-Tompkins-style envelope (timing-oriented, not a linear envelope), no MVC normalization.
- **Muscle-force outputs** were normalized within each movement condition (relative share), so they are not absolute activation and not comparable across tasks.

## 4. Key Results and Benchmarks

**Kinematics (marker-derived displacement, 5 participants)**

| | P1 | P2 | P3 | P4 | P5 |
|---|---|---|---|---|---|
| Maximum opening (MO) | 32.53 mm | 23.45 mm | 29.57 mm | 23.33 mm | 37.53 mm |
| Submaximal opening (SMO) | 17.32 mm | 15.58 mm | 23.82 mm | 21.14 mm | 10.03 mm |
| SMO/MO | 53.25% | 66.45% | 80.55% | 90.59% | 26.72% |
| Opening angle, mean +/- SD | 13.75 +/- 0.17 deg | 12.90 +/- 1.87 deg | 14.10 +/- 0.52 deg | 14.21 +/- 0.20 deg | 11.97 +/- 1.40 deg |

MO was lower than the clinical reference of 49.80 mm (Loster et al.); the authors attribute this to small body size, cautious performance and possible mouthpiece restriction (not tested; no mouthpiece-free condition). Maximum opening was **excluded from inverse dynamics** because the unscaled model showed excessive anterior condylar translation and dislocation.

**Right-TMJ model resultant force, P1 only** (primary output; left side treated as unreliable because of left-sided muscle overactivation after marker registration)

| Task | Mean resultant | Peak |
|---|---|---|
| Submaximal open-close | 79.11 N | 133.83 N |
| Lateral excursion | 22.48 N | 56.32 N |
| Protrusion-retrusion | 5.06 N | 17.36 N |

**Muscle-force shares, P1** (Table 4; the extracted table lost the 12 column headers, so only the unit the authors name is identified here): the superior head of the lateral pterygoid had the largest normalized contribution in all three tasks: **50.28%** (mean force 62.95 N) in submaximal opening, **32.33%** (39.20 N) in lateral excursion and **47.74%** (78.79 N) in protrusion-retrusion. The two next-largest units per task were 15.58-22.82% (submaximal opening 18.75% and 17.90%; protrusion-retrusion 22.30% and 15.58%; lateral excursion 22.82% and 21.49%), and most other units were below 5%. The remaining 11 units cannot be named from the text and should be read from the paper's Table 4.

**Spikes in excluded participants**: frame-to-frame force jumps up to 39.0 N (P2), 83.9 N (P4), 272.4 N (P5) within 0.01 s; peak resultant up to 431.9 N; up to 127 outlier samples per trial. P1 had none and a maximum jump of 37.0 N.

**CORA masseter waveform comparison (exploratory)**: P1 scores 0.8810 / 0.6249 (open-close L/R), 0.5169 / 0.5951 (protrusion-retrusion L/R), 0.3710 / 0.6164 (lateral excursion L/R), mean 0.6009; all 24 comparisons in 4 participants 0.6406 +/- 0.1514 (range 0.2335-0.8810). Signal construction, scaling, trial handling and CORA settings were not recoverable, so the authors explicitly do not treat these as verification.

## 5. Limitations and Future Work

- **The superior-head result is a hypothesis, in the authors' words**: no sensitivity analysis; lateral pterygoid not measurable by surface EMG; depends on recruitment criterion, muscle-force capacities, geometry, the division/attachment approximation of the pterygoid units and prescribed kinematics; straight-line muscle paths without wrapping may distort pterygoid moment arms. The authors also state that classical intramuscular EMG ties opening to the inferior head (with the suprahyoids) and the superior head to closing/clenching, and that their prediction diverges from it.
- n = 5, one analysed in detail (selected post hoc; selection bias acknowledged); P3 failed from an unrecoverable model error.
- Generic CT geometry of a 40-year-old man, unscaled, in young women; left-side outputs unreliable; mechanism not tested.
- sEMG covers masseter only; suprahyoids, pterygoids and temporalis not recorded; CORA not reproducible.
- No disc in the model, so the force is a joint-constraint resultant, not disc or cartilage stress; no directional (A-P, M-L, S-I) interpretation made; no comparable published values for unloaded border movements, so magnitudes were not used for validation.
- Mouthpiece effects (occlusion, vertical dimension, movement) unquantified; no reliability or uncertainty analysis; temporalis persistent activity not to be read as stabilization.
- Future: larger, anatomically personalized (CT/CBCT) and patient cohorts, sensitivity/uncertainty analysis, mouthpiece-free and face-bow comparison, intramuscular EMG validation.
- Brief-vs-paper check: the paper confirms the superior-head claim and the unvalidated-hypothesis framing, but detailed force data are **P1 only, not 5 women**; "5 women" applies to kinematics only.

## 6. Related Work

- [[tmj/tuz-2022-suprahyoid-muscles-mouth-opening-inverse-dynamic-model]] — earlier inverse-dynamic jaw-opening model (abstract-only) with and without the lateral pterygoid.
- [[tmj/mehl-2025-centers-of-rotation-terminal-hinge-axis-jaw-opening]] — measured opening kinematics (rotation center, condylar translation).
- [[tmj/murray-2022-lateral-medial-pterygoid-intramuscular-emg-speech-jaw-movement]] — CT-verified intramuscular EMG of the inferior lateral pterygoid head leading jaw opening in speech.
- [[tmj/antonopoulou-2012-superior-lateral-pterygoid-attachment-variations]] — superior-head attachment variants to condyle vs disc-capsule.

## 7. Glossary

- Inverse dynamics: computing the muscle and joint forces needed to produce a prescribed motion.
- Force-dependent kinematics (FDK): joint formulation in which secondary translations are solved from joint forces.
- Muscle redundancy: more muscles than degrees of freedom, so recruitment is chosen by an optimization criterion.
- CORA (CORrelation and Analysis): 0-1 score of similarity between two time-series signals.
- SMO/MO: submaximal-to-maximum opening displacement ratio.
