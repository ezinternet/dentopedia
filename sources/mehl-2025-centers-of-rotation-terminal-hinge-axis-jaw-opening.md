---
title: "Location of centers of rotation and existence of terminal hinge axes during jaw movements – a preliminary in vivo clarification"
authors: Mehl AC, Woodford SC, Robinson DL, Abduo J, Lee PVS, Ackland DC
year: 2025
doi: 10.1007/s00784-025-06619-4
category: [tmj]
source_collection: pubmed-text
full_text: true
pmid: "41137937"
pmcid: PMC12553608
source_url: https://pmc.ncbi.nlm.nih.gov/articles/PMC12553608/
text_path: /Users/oracleneo/llm-wiki/papers/mehl-2025-centers-of-rotation-terminal-hinge-axis-jaw-opening.txt
text_filename: mehl-2025-centers-of-rotation-terminal-hinge-axis-jaw-opening.txt
---

## Why Ingested
Surveillance 2026-12-18 for the TMJ jaw-movement simulator (`interactives/2026-12-17_tmj-jaw-movement-simulator.html`), which draws a hinge axis and a two-stage (rotation-then-translation) opening. The wiki's only statement of opening mechanics is the textbook "first half rotation, second half translation" line in → [[tmj/young-2015-internal-derangements-tmj-anatomy-diagnosis-management]]; this in vivo kinematic study directly tests (and does not support) the pure-rotation initial phase. It also bears on the arbitrary hinge-axis/facebow critique in → [[occlusion/biren-2025-virtual-articulator-occlusal-contacts-increased-vertical-dimension]].

## Three-line Summary
Preliminary in vivo kinematic study of 8 healthy adults (16 condyles): optoelectronic jaw tracking (100 Hz, 0.13 mm precision) registered to CBCT-segmented skull/mandible to locate the center of rotation (CoR) of mouth opening and build rotation-translation diagrams.
The fixed CoR of full opening (Reuleaux method) lay 32.4 ± 7.4 mm caudal and 0.2 ± 10.8 mm posterior to the condyle center (near the occlusal plane, behind the ramus), matching a theory assuming linearly combined rotation+translation (R² = 0.890); condylar translation averaged 5.51 ± 1.05 mm per 10° rotation, and in no case was translation < 3 mm over the first 10 mm (~7°) of opening.
No pure condylar rotation (terminal hinge axis near the condyle) was observed in initial opening, so the rotation-then-translation model and articulator/facebow concepts built on a terminal hinge axis need re-evaluation — but n = 8, healthy, single-session, authors call it preliminary.

## 세줄요약
건강 성인 8명(과두 16개)을 대상으로 광학식 하악운동 추적(100 Hz, 정밀도 0.13 mm)을 CBCT 분할 두개골·하악 모델에 정합한 예비 생체 내(in vivo) 운동학 연구로, 개구 시 회전중심 (Center of Rotation, CoR)과 회전-이동 도표 (rotation-translation diagram)를 분석했다.
최대 개구의 고정 회전중심(Reuleaux법)은 과두 중심에서 아래로 32.4 ± 7.4 mm, 뒤로 0.2 ± 10.8 mm(교합평면 부근·하악지 후방)였고 회전+이동 선형 결합 이론값과 일치(R² = 0.890); 과두 이동은 평균 회전 10°당 5.51 ± 1.05 mm, 초기 10 mm(~7°) 개구에서 이동이 3 mm 미만인 증례는 없었다.
초기 개구 시 순수 과두 회전(과두 근처 종말 접번축 (Terminal Hinge Axis, THA))은 관찰되지 않아, "전반 회전·후반 활주" 모델과 THA 기반 교합기·안궁 개념은 재검토가 필요하다 — 단 n = 8, 건강인, 저자 스스로 예비 연구로 규정.

## 1. Document Information
- **Journal**: Clin Oral Investig 2025;29(11):530 (epub 2025-10-25)
- **DOI**: 10.1007/s00784-025-06619-4
- **Institution**: University of Zurich (Switzerland) and University of Melbourne (Australia)

## 2. Key Contributions
- MATLAB visualization tool fusing CBCT-segmented anatomy with optoelectronic jaw tracking, allowing trajectories of any landmark (anatomic condyle center vs arbitrary axis points) to be displayed in a virtual skull.
- Direct measurement of the fixed CoR of full mouth opening and validation against a closed-form theoretical CoR (Mehl 2020) derived from condyle displacement (Δy, Δz) and opening angle Δα, assuming a constant translation/rotation ratio.
- Quantitative (regression-slope) rotation-translation diagrams per condyle for full opening and its thirds, replacing the visual 3-class ranking of Hugger et al. 2020.

## 3. Methodology and Architecture
- **Design**: Preliminary in vivo kinematic (biomechanical) study, healthy volunteers; data from the Woodford et al. 2023 Melbourne cohort.
- **n**: 8 healthy participants with nearly full dentition, no TMD history, no orthodontic history (16 condyles).
- **Imaging**: CBCT (Aquilion One), 0.4 mm isotropic voxels, supine in maximum occlusion; segmentation in Mimics / 3-Matic.
- **Tracking**: subject-specific maxillary and mandibular tracking plates with retroreflective marker triads; 4-camera Vicon Vero at 100 Hz, 10 Hz low-pass; precision 0.13 mm. Five cycles each of maximum opening, protrusion, left/right excursion. Registration via laser-scanned casts (Artec Spider, 0.05 mm) superimposed on CBCT teeth; coordinate system referenced to the occlusal plane.
- **Landmarks**: incisal point; condyle center = midpoint of lateral and medial poles; four offset test points mimicking arbitrary facebow axis errors (caudal-lateral, cranial, dorsal, ventral).
- **CoR**: Reuleaux method using incisal point + chin (protuberantia mentalis), frames within 3 mm of habitual occlusion paired with frames within 3 mm of maximum opening (50–100 CoR estimates averaged per participant); compared with theoretical CoR by linear regression (Pearson).
- **Rotation-translation diagram**: condyle-center path length vs mandibular rotation angle; regression slope expressed as mm per 10°; < 2 mm/10° interpreted as predominantly rotational.

## 4. Key Results and Benchmarks
| Measure (relative to condyle center) | n | Min | Max | Mean ± SD |
|---|---|---|---|---|
| Measured CoR Δy (Reuleaux) | 16 | −19.0 | 10.9 | −0.2 ± 10.8 mm |
| Measured CoR Δz (Reuleaux) | 16 | 19.8 | 44.8 | 32.4 ± 7.4 mm (caudal) |
| Theoretical CoR Δy | 16 | −19.8 | 16.7 | −0.7 ± 11.9 mm |
| Theoretical CoR Δz | 16 | 23.5 | 55.1 | 38.0 ± 10.1 mm (caudal) |

- All measured CoRs lay within ±10 mm of the occlusal plane and ±12 mm of the posterior ramus.
- Measured vs theoretical CoR: y-coordinate fit 0.5 + 1.05x, R² = 0.890; z-coordinate fit 0.36 + 1.25x, R² = 0.890 (both p < 0.05).
- After converting Merema et al. 2022 (Frankfurt-horizontal frame, CoR 28 mm caudal / 5.5 mm posterior) to the occlusal-plane frame: 28.5 mm and −0.5 mm — comparable.
- Rotation-translation slope, full opening: 5.51 ± 1.05 mm per 10°. Per-condyle full-opening slopes ranged 3.26–6.81 mm/10°; first-third slopes 3.48–10.45 mm/10° (no initial segment below 3 mm/10°).
- Only one case showed segments near 2 mm/10° (right third part 2.01; left third part 0.98) — at the **end** of opening, not the start.
- First 10 mm of incisal opening ≈ 7° (± 0.5°) rotation; no case had < 3 mm condylar translation in that span. Even 3 mm translation over this span places the (instantaneous) CoR ≥ 20 mm from the condyle center.
- Curves were mostly linear with a slight sigmoidal flattening near maximum opening (rotational share increasing late).
- Using the CoR instead of the condyle center as reference, full opening approximates pure rotation with reference-point translation never exceeding 4 mm.
- Offset reference points (cranial/caudal, anterior/posterior) visibly changed trace shape in the sagittal plane; medial-lateral offsets had little effect.

## 5. Limitations and Future Work
- Small sample (n = 8), healthy adults only; authors label the work preliminary and call for larger samples.
- Only opening analysed for CoR; protrusion/excursions recorded but not quantified here.
- Fixed CoR is an average over full opening; instantaneous behaviour inferred from rotation-translation slopes rather than helical-axis analysis.
- CBCT in supine maximum occlusion while tracking was seated; segmentation and registration error not separately reported.
- Theoretical-vs-measured agreement is supportive, not definitive proof (authors' own caveat).

## 6. Related Work
- young-2015 (internal derangement review): states ~first half of opening is rotation and second half translation — this study's data conflict with a pure-rotation initial phase.
- Merema et al. 2022: earlier fixed CoR ~28 mm caudal / 5.5 mm posterior (FHP frame); concordant after frame conversion.
- Hugger et al. 2020: rotation-translation diagrams mostly linear or slightly sigmoidal; reference points not tied to anatomy.
- Woodford et al. 2023: source cohort and tracking method; TMJ total joint replacement design implications (CoR-near placement shortens translation rails).
- biren-2025: virtual facebow on arbitrary Beyron hinge-axis points did not reduce occlusal deviations — consistent with arbitrary axis points lying far from the true CoR.

## 7. Glossary
- **Terminal hinge axis (THA)**: hypothetical axis of pure mandibular rotation during initial opening, classically placed near the condyles and used to mount articulators.
- **Center of rotation (CoR)**: single fixed point about which the mandible's start and end positions are related by pure rotation (here for full opening).
- **Reuleaux method**: geometric CoR construction from the perpendicular bisectors of two points' displacement vectors.
- **Rotation-translation diagram**: plot of condyle-center path length against mandibular rotation angle; slope (mm/10°) indexes how much translation accompanies rotation.
- **Arbitrary axis point**: standard skin/facebow reference point near the condyle used instead of a kinematically located axis.
