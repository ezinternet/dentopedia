---
title: "Biomechanical Evaluation of Framework Materials in All-on-Four Versus All-on-Six Prostheses: A Finite Element Study"
authors: "Lala Cabbarova, Ali Rıza Tunçdemir, Reza Mohammadi"
year: 2026
doi: 10.1002/cre2.70277
pmcid: PMC12834504
pmid: "41587412"
category: [implants]
source_collection: pubmed-text
full_text: true
source_url: https://pmc.ncbi.nlm.nih.gov/articles/PMC12834504/
text_path: /Users/oracleneo/llm-wiki/papers/cabbarova-2026-all-on-four-six-framework-fea.txt
text_filename: cabbarova-2026-all-on-four-six-framework-fea.txt
---

## Why Ingested

상악 풀아치 보철 계획에서 All-on-4 vs All-on-6 결정과 프레임워크 소재 선택은 핵심 임상 의사결정. 기존 [[wiki/overviews/tilted-axial-implant-angled-abutment-overview]]에 소재별 응력 분포 비교 데이터가 없음. 이 FEA는 PEEK·PEKK·Trilor·Trinia 등 신소재까지 포함해 All-on-4/6 6가지 소재 조합 12모델을 체계적으로 비교.

## Three-line Summary

FEA study comparing All-on-Four vs All-on-Six mandibular full-arch configurations across 6 framework materials (titanium, zirconia, PEEK, PEKK, Trilor, Trinia) with 150 N bilateral vertical loading on a CBCT-based mandible model (12 models total).

All-on-Six produced more homogeneous, lower stress in peri-implant bone and screws across all materials vs All-on-Four; PEEK/PEKK frameworks transmitted the highest stress to implants and bone (low elastic modulus = more deformation = more load transfer); titanium/zirconia distributed stress most favorably; FRC composites (Trilor/Trinia) showed intermediate clinically acceptable performance.

All-on-Six + rigid frameworks (Ti/Zr) is the biomechanically optimal combination; PEEK/PEKK transmitted the most stress to bone and components in this model (all bone values stayed below resorption thresholds, so FEA alone does not make them contraindicated); FRC materials are viable alternatives if aesthetic or weight constraints exist; All-on-Four's distal cantilever amplifies stress concentration regardless of material.

## 세줄요약

하악 All-on-4 vs All-on-6, 6가지 프레임워크 소재 FEA 비교(12모델; 150 N 양측 수직 교합력).

All-on-6가 전 소재에서 하중 분산 우수 — 원심 임플란트·골·나사 응력 감소; PEEK·PEKK(낮은 탄성계수)는 임플란트·골에 응력 최대 집중; Ti·Zr는 최소 응력; FRC(Trilor·Trinia) 중간값으로 임상 허용 수준.

All-on-6 + Ti/Zr = 최적 생역학 조합; PEEK/PEKK는 골·부품 전달 응력이 가장 큼(단 골 응력은 흡수 임계값 미만이며, FEA만으로 금기라 할 수 없음); FRC는 PEEK보다 우수하나 Ti/Zr 대비 열등; All-on-4 선택 시 강성 프레임워크 필수이며 캔틸레버 최소화 필수.

## 1. Document Information

- **Study type**: 3D Finite Element Analysis (FEA)
- **Model**: Single edentulous mandible CBCT (one patient, Necmettin Erbakan University)
- **Journal**: Clinical and Experimental Dental Research, 2026

## 2. Key Contributions

- First systematic FEA comparing All-on-4 vs All-on-6 across 6 framework materials including newer FRC composites (Trilor, Trinia)
- Quantifies the elastic modulus effect: low-E materials (PEEK/PEKK) paradoxically increase implant-level stress by transmitting more deformation
- Confirms All-on-6's biomechanical advantage: more implants → shorter cantilever per implant → lower distal stress concentration
- Framework-material stress ranking in All-on-Four cortical bone: PEEK > PEKK > Trilor > Trinia > Ti ≈ Zr

## 3. Methodology

- All-on-4 model: 2 axial anterior + 2 posterior at 30° distal tilt; 10 mm distal cantilever
- All-on-6 model: 2 axial anterior + 2 at 15° (premolar region) + 2 at 30° (molar region); no cantilever
- All implants: 3.7 mm × 10 mm, multi-unit abutments 2 mm gingival height
- Loading: bilateral 150 N vertical, fully fixed (encastre) mandible
- Osseointegration: "tie" constraints at implant-bone interface
- Screw preload: 25 Ncm tightening torque → 781 N preload
- Material E values: cortical bone 13,700 / Ti 110,000 / Zr 210,000 / PEEK 4,200 / PEKK 5,100 / Trinia 18,500 / Trilor 26,000 MPa

## 4. Key Results

Framework stress (vMS) in All-on-Four vs All-on-Six:
| Material | All-on-4 (MPa) | All-on-6 (MPa) | Reduction |
|----------|---------------|----------------|-----------|
| PEEK | 805.7 | 101.7 | ~87% |
| PEKK | 692.3 | 100.2 | ~86% |
| Titanium | 1117 | 206.7 | ~81% |
| Trilor | 818.2 | 145.7 | ~82% |
| Trinia | 794.5 | 134.9 | ~83% |
| Zirconia | 1372 | 227.2 | ~83% |

- All-on-Six reduces cortical bone stress across all materials
- PEEK/PEKK → highest stress in implants, abutment screws, peri-implant bone (low E → greater deformation → more load to interface)
- FRC (Trilor/Trinia): intermediate — better than PEEK, worse than Ti/Zr
- Highest abutment stress: posterior implants in All-on-4 regardless of material

## 5. Limitations

- Single patient CBCT model; no anatomical variation
- Isotropic, linear elastic material properties (biological tissues are viscoelastic, anisotropic)
- Static loading only; fatigue/cyclic effects not modeled
- No clinical validation of the 150 N bilateral loading assumption

## 6. Related Work

- Bhering et al.: All-on-6 reduces stress vs All-on-4 — consistent
- Silva et al.: cantilever length × distal bone stress — consistent
- Lee et al.: PEEK frameworks in implant prosthetics — consistent direction

## 7. Glossary

- **vMS**: von Mises stress (principal stress measure for ductile materials)
- **E**: Young's modulus / elastic modulus (stiffness; higher E = stiffer, better load distribution)
- **PEEK**: Polyetheretherketone (semi-crystalline thermoplastic; E≈4,200 MPa — much lower than bone)
- **PEKK**: Polyetherketoneketone (newer thermoplastic; E≈5,100 MPa)
- **Trilor/Trinia**: FRC (fiber-reinforced composite) CAD-CAM materials; intermediate stiffness
- **Cantilever effect**: Stress amplification distal to last implant — proportional to cantilever length
