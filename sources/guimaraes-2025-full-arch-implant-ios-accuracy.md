---
title: "Accuracy of intraoral scanners for full-arch implant scanning in the Maxilla using horizontal scanbody"
authors: "Guimarães AS et al."
year: 2025
doi: "10.1371/journal.pone.0332174"
category: [digital-workflow]
source_collection: pubmed-abstract
---

## Three-line Summary

In vitro study (6-implant maxillary model, 6 IOS, 2 scanbody types, 2 software platforms, n=10) comparing angular and 3D positional accuracy for full-arch implant scanning.

Primescan achieved the best angular deviation trueness (0.35°); Medit i900 best 3D positional trueness (35.25 µm); iTero Lumina best 3D positional precision; horizontal scanbody reduced angular deviation across scanners.

IOS choice should be metric-specific: Primescan for angular accuracy, i900 for 3D position; horizontal scanbody design is preferable for angular accuracy.

## 세줄요약

타이포돈트 상악 6임플란트 모델(6개 구강내스캐너(IOS), 스캔바디 2종, 소프트웨어 2종, n=10) — 전악 임플란트 스캔 각도 편차 및 3D 위치 편차 비교.

프라임스캔(Primescan) 각도 편차(Angular Deviation) 진도성 최우수(0.35°); Medit i900 3D 위치 진도성 최우수(35.25 µm); 수평형 스캔바디가 각도 정확도 개선.

지표별 최적 스캐너 다름: 각도 정확도 → 프라임스캔, 3D 위치 → i900; 수평형 스캔바디 디자인 권장.

## Why Ingested
6개 IOS 전악 임플란트 스캔 비교 — 프라임스캔 각도 편차 최우수(0.35°); 스캔바디 디자인 영향 정량화.
→ [[digital-workflow/primescan-clinical-performance-overview]]
→ [[digital-workflow/ender-2026-complete-arch-accuracy-six-ios]]

## One-line Summary
In vitro 6-implant maxillary model (6 IOS, 2 scanbody types, 2 software, n=10): Primescan best angular deviation trueness (0.35°); i900 best 3D position trueness (35.25 µm); iTero Lumina best 3D precision.

## 한줄요약
타이포돈트 6임플란트 상악 모델(6개 IOS, 스캔바디 2종, n=10): 프라임스캔 각도 편차 최우수(0.35°); i900 3D 위치 최우수(35.25 µm); 수평형 스캔바디가 각도 정확도 개선.

## 1. Document Information
- Journal: PLoS One, vol. 20, issue 12, e0332174, 2025 (epub 2025-12-05)
- Authors: Guimarães AS, Mendonça TS, Borella PS, Khalil G, Li J, Al-Tarawneh S, Lopes LG, Mendonça G
- Affiliations: Federal University of Goiás (Brazil); Virginia Commonwealth University; University of Michigan; AOX Digital Designs

## 2. Key Contributions
- Differentiates Primescan performance by metric: best ANGULAR deviation (0.35°) but not best 3D positional deviation (i900L best at 35.25 µm)
- Establishes scanbody design effect: horizontal (SBH) → lower angular deviation; cylindrical (SBC) → lower 3D position deviation
- 6-way comparison including newer scanners (Trios 4, Trios 5, Medit i700/i900, iTero Lumina) not all present in prior studies
- Two-software analysis (Blender + Evalumap) confirms findings are not software-dependent
- E4 desktop scanner differs significantly from all IOS in all metrics — confirms IOS accuracy gap vs lab scanner benchmark

## 3. Methodology and Architecture
- In vitro lab study; master model with 6 implants (standardized positions)
- 6 IOS: Primescan, Trios 4, Trios 5, Medit i700, Medit i900, iTero Lumina
- Reference: desktop scanner E4 (Medit)
- Scanbody types: SBH (horizontal) and SBC (short cylindrical), tested with 2 different software (Blender, Evalumap)
- N=10 scans per IOS per scanbody-software combination
- Trueness: n=1,437 measurements; Precision: n=6,478 measurements
- Statistics: Kruskal-Wallis test, Bonferroni correction, multiple comparisons
- Outcomes: 3D positional deviation (3D_dev, µm) and angular deviation (Ang_dev, degrees)

## 4. Key Results and Benchmarks

**Trueness — 3D positional deviation (median):**
- Best: i900L 35.25 µm
- Primescan: (not lowest — mid-range; exact value not in abstract)
- Significant effect of IOS on 3D_dev (p<0.001)

**Trueness — Angular deviation:**
- Best: **Primescan 0.35°**
- Significant effect of IOS on Ang_dev (p<0.001)

**Precision — 3D positional deviation:**
- Best: iTero Lumina 18.81 µm

**Precision — Angular deviation:**
- Best: i900L 0.19 µm

**Scanbody design:**
- SBH (horizontal): lower angular deviation
- SBC (cylindrical): lower 3D position deviation
- Significant difference SBH vs SBC for both trueness and precision

## 5. Limitations and Future Work
- In vitro only — clinical conditions (soft tissue, saliva, patient movement) not tested
- 6-implant model in a fixed configuration — results may vary with different implant positions or numbers
- Full-text data (exact Primescan 3D_dev values) not in abstract — angular deviation is the primary Primescan finding reported
- Two-software analysis adds robustness but study-specific software settings may influence results

## 6. Related Work
- Ender 2026 (in vivo, 6 IOS, dentate): Primescan best trueness — compatible (different scenario: dentate vs implant)
- Pozzi 2025 NMA: SPG superior for fully edentulous implant full-arch — this study adds IOS-specific implant angular accuracy data

## 7. Glossary
- **3D_dev (3D positional deviation)**: distance from actual implant centroid to scanned position (µm)
- **Ang_dev (angular deviation)**: angle between actual and scanned implant axis (degrees)
- **SBH**: horizontal scanbody design; **SBC**: short cylindrical scanbody design
- **E4**: Medit E4 desktop lab scanner (reference)
