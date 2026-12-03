---
title: "New Virtual Reality Educational Tool for Evaluating Dental Mirror Technique Skills: A Pilot Study"
authors: "Nagasawa R, Sato T, Isogai Y, Yamada Y, Imamura T, Fujii N"
year: 2025
date: 2025-12-01
doi: "10.3390/dj13120566"
category: [dental-instruments]
source_collection: pubmed-text
full_text: true
pmid: "41440324"
pmcid: "PMC12731970"
source_url: https://pmc.ncbi.nlm.nih.gov/articles/PMC12731970/
text_path: /Users/oracleneo/llm-wiki/papers/nagasawa-2025-vr-dental-mirror-technique-evaluation.txt
text_filename: nagasawa-2025-vr-dental-mirror-technique-evaluation.txt
---

## Why Ingested
Requested for a staff-education lesson on dental mirrors (2026-12-03 PubMed surveillance): the wiki held no paper on mirror handling. Before this ingest, the only mirror content was a passing recommendation to use a front-surface mirror with defogging for indirect vision in [[wiki/sinus-lift/lateral/sun-2026-lift-with-precision-microsurgical-application]]. This paper provides measured metrics for mirror technique (MT) and how they vary with clinical experience. It also sits beside the VR patient-education trial [[wiki/periodontics/oral-hygiene-instruction/kwon-2026-effectiveness-virtual-reality-based-toothbrushing]], which applies VR to patients rather than operators.

## Three-line Summary
Single-centre pilot (Niigata University, n=87: 25 instructor dentists ≥9 y experience, 24 graduate students, 17 trainee dentists, 21 sixth-year students) using a custom VR system (HMD + 3D controllers, 20 mm virtual mirror, 3 mm virtual caries on teeth 12/21/31/42, 12 o'clock position) to score mirror technique.
Instructors placed the lesion closest to the mirror centre (e.g. tooth 21, Trial 1: 1.18 mm vs 1.56 mm for students, p=0.003, d=0.48; tooth 31: 0.87 vs 1.69 mm, d=1.39), with larger lesion image ratios and ellipticity nearer 1 (0.89 vs 0.86 for trainees); mirror use with the non-dominant hand (Trial 2, alongside a handpiece) widened the distance (ID 1.11→1.25 mm, TD 1.34→1.74 mm).
Shows mirror skill can be measured objectively and tracks experience, but this is a validation pilot only: anterior teeth only, no haptics or tissue collision, no link to clinical outcomes, and no learning-gain trial.

## 세줄요약
단일기관 파일럿 연구다(니가타대, n=87: 경력 9년 이상 지도치과의 25명, 대학원생 24명, 수련의 17명, 6학년 학생 21명). 가상현실 (Virtual Reality, VR) 머리착용 디스플레이 (Head-Mounted Display, HMD)와 20 mm 가상 미러로 전치부(12·21·31·42) 3 mm 우식 병소를 비춰 보게 하고, 미러 테크닉 (Mirror Technique, MT)을 점수화했다.
지도의 그룹은 병소를 미러 중심에 가장 가깝게 맞췄다(21번 Trial 1: 1.18 vs 학생 1.56 mm, p=0.003; 31번: 0.87 vs 1.69 mm). 상 면적비가 크고 타원율이 1에 더 가까웠다(0.89 vs 수련의 0.86). 핸드피스와 함께 비주사용손으로 미러를 잡으면(Trial 2) 중심거리가 늘었다(지도의 1.11→1.25 mm, 수련의 1.34→1.74 mm).
미러 숙련도를 객관적 수치로 잴 수 있고 그 수치가 임상경력과 함께 움직인다는 근거다. 다만 전치부만 다뤘고, 촉각·연조직 충돌이 없으며, 실제 임상 수행이나 학습효과와의 연결은 검증하지 않은 파일럿이다.

## 1. Document Information
- **Journal**: Dentistry Journal (Basel) 2025;13(12):566
- **DOI**: 10.3390/dj13120566
- **Institution**: Division of Dental Clinical Education, Faculty of Dentistry, Niigata University, Japan (with Niigata University Faculty of Engineering)
- **Ethics**: Niigata University Hospital Ethics Committee, approval 2018-0332

## 2. Key Contributions
- A VR mirror-technique system in which the virtual mirror reflects the scene according to the user's tracked head position and gaze. The operator's view, including the mirror image, can be mirrored to a monitor so an instructor sees exactly what the trainee sees.
- Four objective mirror-technique metrics: (1) distance between the mirror centre and the lesion's mirror-image centre (visibility), (2) lesion image area as a fraction of the mirror (detail), (3) ellipticity of the circular lesion's image (distortion or angulation; 1 = undistorted), (4) manipulation time (smoothness).
- Shows these metrics separate experienced instructors from less experienced groups, i.e. mirror technique is an experience-dependent skill.
- Shows a dominant-hand advantage persists even in experienced operators (Trial 1, mirror in the right hand, outperformed Trial 2, mirror in the left hand with a handpiece in the right).

## 3. Methodology and Architecture
- **Design**: Single-centre cross-sectional comparison of four experience groups on a VR simulator (pilot validation study).
- **n**: 87 participants. ID (instructor dentists, 9–36 y experience) 25; GS (graduate students, 1–4 y) 24; TD (trainee dentists, about 3 months) 17; ST (6th-year students, about 6 months of clinical practice) 21. Three ST were left-handed but all used the right hand clinically.
- **System**: Unity engine; mirror and air-turbine models built in Blender; dentition and tongue model (NISSIN) 3D-scanned; HTC VIVE Pro2 controllers. Virtual mirror 20 mm diameter; black caries lesion 3 mm. Lips and cheeks were replaced by a frame, and there were no rigid-body or collision physics.
- **Tasks**: 5-minute familiarisation. Trial 1: mirror in the right hand, view the whole lesion. Trial 2: mirror in the left hand and turbine in the right, confirm lesion removal without the turbine tip covering the lesion image. Four randomly ordered target teeth (12, 21, 31, 42); 12 o'clock position; occlusal plane perpendicular to the floor.
- **Endpoint rule**: the participant stops when the mirror position is judged appropriate ("entire mirror visible", "mirror must not penetrate tongue, mucosa or teeth"); a screenshot is analysed in ImageJ and MATLAB.
- **Statistics**: Data were non-normal (Kolmogorov–Smirnov), so the Friedman test with Bonferroni multiple comparisons was used; effect size d was reported. A nine-item questionnaire was also given.

## 4. Key Results and Benchmarks

**Distance between mirror centre and lesion image (mm; smaller = better)**

| Tooth / Trial | ID | GS | TD | ST | Notable contrasts |
|---|---|---|---|---|---|
| 21, Trial 1 | 1.18 | 1.59 | — | 1.56 | ID vs GS p<0.001 (d=−0.59); ID vs ST p=0.003 (d=−0.48) |
| 12, Trial 1 | 1.33 | 1.62 | — | 1.77 | ID vs GS p=0.035; ID vs ST p<0.001 |
| 31, Trial 1 | 0.87 | 1.03 | 1.07 | 1.69 | ID vs ST p<0.001 (d=−1.39) |
| 42, Trial 1 | 1.06 | 1.47 | 1.43 | 1.64 | ID vs ST p<0.001 (d=−0.91) |
| 12, Trial 2 | 1.30 | 1.64 | 2.04 | 1.70 | ID vs TD p<0.001 (d=−1.00) |
| 42, Trial 2 | 1.04 | 1.71 | 1.81 | 1.66 | ID vs TD p<0.001 (d=−1.18) |

- Dominant vs non-dominant hand: ID 1.11 vs 1.25 mm (p=0.010, d=−0.21); TD 1.34 vs 1.74 mm (p<0.001, d=−0.50).
- Tooth 31 gave smaller distances than the maxillary teeth in all groups.

**Lesion image area ratio (% of mirror; larger = better)**: ID was highest. For example, tooth 12 Trial 1: ID 3.46%, GS 3.32%, ST 3.23%, TD 2.93% (ID vs TD d=1.18). Pooled Trial 1: ID 3.01% vs TD 2.61% (p<0.001, d=0.86). The maxillary teeth gave higher ratios than the mandibular teeth, which the authors attribute to the limits of the 12 o'clock position.

**Ellipticity (1 = undistorted circle)**: ID 0.89 vs TD 0.86 in both trials (Trial 1 p<0.001, d=0.40; Trial 2 p=0.0035, d=0.34).

**Manipulation time**: GS was slowest. For example, tooth 12 Trial 1: ID 7.4 s, GS 11.3 s, TD 8.1 s, ST 7.9 s. Task ① was longest in every group (e.g. ID 8.6 s vs 5.4 s at task ④), then times plateaued. The authors read this as rapid adaptation to the VR controls.

**Questionnaire**: under half had prior VR experience. 80–90% had no cybersickness. More than 80% in every group rated the system effective for mirror-technique education and preferred it to manikin-based mirror training. Opinion on cost was split.

## 5. Limitations and Future Work
- Anterior teeth only. Sites that most need mirror technique (e.g. distal surfaces of the last molars) were not tested.
- No haptic feedback, no lip or cheek elasticity, and no collision or penetration prevention, which made distance judgement hard.
- Cross-sectional with no training intervention, so it shows the metrics discriminate experience but not that VR practice improves mirror skill. There was no correlation with real clinical performance.
- Single centre; uneven group sizes; GS slowness is attributed to less clinical time in the Japanese graduate curriculum.
- Effect sizes are mostly small to moderate (|d| about 0.2–0.6), with some large (|d| about 0.9–1.4).

## 6. Related Work
- sun-2026 (sinus-lift/lateral): recommends a front-surface mirror plus defogging for indirect vision in transcrestal sinus elevation, a clinical setting where mirror technique matters.
- kwon-2026 (periodontics/oral-hygiene-instruction): VR used for patient toothbrushing instruction; a different target (patient, not operator).
- van-dis-1996 (dental-instruments): illuminated vs conventional mirror for student examinations, the device side of mirror-based examination.

## 7. Glossary
- **Mirror technique (MT)**: the skill of positioning a dental mirror so the target appears centred, large and undistorted for indirect vision and illumination.
- **Distance between centres**: mm between the mirror's centre and the centre of the target's reflected image; a visibility index.
- **Ellipticity**: minor/major axis ratio of a circular target's reflected image; values near 1 indicate a near-perpendicular, undistorted view.
- **HMD (head-mounted display)**: VR headset that tracks head position so the reflected image updates with the viewer's gaze.
- **12 o'clock position**: operator seated directly behind the patient's head.
