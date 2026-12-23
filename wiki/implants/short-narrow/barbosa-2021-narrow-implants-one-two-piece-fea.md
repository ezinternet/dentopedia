---
title: "Comparative analysis of stress distribution in one-piece and two-piece implants with narrow and extra-narrow diameters: A finite element study"
authors: Fabricia Teixeira Barbosa, Luiz Carlos Silveira Zanatta, Edelcio de Souza Rendohl, Sergio Alexandre Gehrke
year: 2021
date: 2021-02-04
doi: 10.1371/journal.pone.0245800
source: barbosa-2021-narrow-implants-one-two-piece-fea.md
category: [implants/short-narrow]
evidence_level: in-vitro
pdf_path: /Users/oracleneo/llm-wiki/papers/barbosa-2021-narrow-implants-one-two-piece-fea.pdf
pdf_filename: barbosa-2021-narrow-implants-one-two-piece-fea.pdf
source_collection: external
tags: []
---

## Three-line Summary

In vitro FEA study (Ansys Workbench) comparing 3 narrow/extra-narrow implant designs — G1: 2.5 mm extra-narrow one-piece; G2: 3.0 mm narrow one-piece; G3: 3.5 mm narrow two-piece Morse taper — under 150 N axial and 30° angled loading in a simulated maxillary lateral incisor site (cortical 1 mm, cancellous bone, porcelain crown).

G1 reached 2188 MPa under angled loading, 93.6% above the titanium limit (1130 MPa); G2 (1375 MPa) and G3 (1330 MPa) were far lower but also above that limit in the results table. Cortical bone stress was lowest in the two-piece G3 under both loads (axial 24.8 MPa vs 104.6 in G1; angled 123.6 MPa vs 607.9 in G1 and 587.5 in G2), and under angled loading all three groups exceeded the 50 MPa bone limit.

Extra-narrow one-piece implants (2.5 mm) should be used with great caution where off-axis forces are expected; the authors judged the 3.0 mm one-piece and 3.5 mm two-piece designs adequate, with the two-piece design giving the better bone stress distribution.

## 세줄요약

FEA 연구(Ansys Workbench): 3가지 소경·초소경 임플란트 모델 — G1 2.5 mm 초소경 one-piece, G2 3.0 mm 소경 one-piece, G3 3.5 mm Morse taper two-piece — 상악 측절치 부위 모델에서 150 N 축하중·30° 경사하중 비교.

G1은 경사하중에서 2188 MPa로 티타늄 한계(1130 MPa)를 93.6% 초과; G2(1375 MPa)·G3(1330 MPa)는 훨씬 낮지만 결과표상 역시 한계를 넘음. 피질골 응력은 두 하중 모두 투피스 G3가 가장 낮고(축하중 24.8 vs G1 104.6 MPa; 경사하중 123.6 vs G1 607.9·G2 587.5 MPa), 경사하중에서는 세 군 모두 골 한계 50 MPa를 초과.

2.5 mm 초소경 원피스 (one-piece) 임플란트는 비축방향 힘이 예상되는 부위에서 매우 신중히 사용; 저자는 3.0 mm 원피스와 3.5 mm 투피스 (two-piece)를 적절하다고 평가했고 골 응력 분포는 투피스가 더 유리.

## Summary

This PLoS ONE FEA study compared stress distribution across three narrow/extra-narrow implant designs (G1: 2.5 mm extra-narrow one-piece; G2: 3.0 mm narrow one-piece; G3: 3.5 mm narrow two-piece Morse taper). Three-dimensional models including cortical bone (1 mm), cancellous bone, cement, and feldspathic porcelain crown (maxillary lateral incisor) were built in Rhinoceros 5.4.1 and analyzed in Ansys Workbench 19.0 under 150 N axial and 30° angled loads.

The critical finding: G1 generated 2188 MPa under angled loading, 93.6% above the titanium limit of 1130 MPa. The table also shows 1375.4 MPa (G2) and 1330.2 MPa (G3) under angled loading and 1593.3 MPa at the G3 cone under axial loading, all above 1130 MPa, although the authors state that axial values stayed below the limits and call the 3.0 and 3.5 mm designs adequate. Cortical bone stress fell in the order G1 > G2 > G3 under both loads: axial 104.55, 85.45 and 24.82 MPa; angled 607.9, 587.47 and 123.6 MPa (G1 391.8% higher than G3). The angled values exceed the 50 MPa bone limit used in the paper in every group. The authors conclude that the two-piece narrow implant gave the better stress distribution in bone.

The authors conclude that extra-narrow one-piece implants (≤2.5 mm) should be used with great caution, especially where off-axis occlusal forces are expected, while narrow one-piece (3.0 mm) and two-piece Morse taper (3.5 mm) implants show adequate biomechanical behavior.

## Key Contributions

- Demonstrated that the 2.5 mm one-piece design exceeds titanium yield limits under angled (30°) loading — a clinically relevant finding for anterior sites with non-axial forces
- Quantified the stress-shielding benefit of Morse taper connections: G3 showed 321% lower cortical bone stress than G1 under axial load
- Applied dual stress criteria (von Mises for titanium + Mohr-Coulomb for bone) for more rigorous structural analysis
- Provided concrete stress thresholds (MPa values) for each implant component and bone compartment

## Methodology

- **Models**: 3 groups (G1: 2.5 mm one-piece; G2: 3.0 mm one-piece; G3: 3.5 mm two-piece Morse taper, 9 mm length each)
- **Software**: Rhinoceros 5.4.1 (geometry) + Ansys Workbench 19.0 (FEA)
- **Bone model**: Cortical bone 1.0 mm thick; cancellous bone below; all contacts bonded except G3 Morse cone (frictional, μ=0.8)
- **Load**: 150 N axial (0°) and angled (30°)
- **Criteria**: von Mises (implant + bone); Mohr-Coulomb (bone, distinguishing tension/compression)
- **Yield limits**: Titanium 1130 MPa; cortical bone 114 MPa (axial) / 50 MPa (angled)
- **Mesh**: 432,020–887,245 elements; 753,005–1,398,103 nodes

## Results

| Group | Diameter | Type | Axial stress (implant) | Angled stress (implant) | Cortical bone (axial) |
|---|---|---|---|---|---|
| G1 | 2.5 mm | One-piece | 224.26 MPa | **2188 MPa** (93.6% over limit) | 104.55 MPa axial / 607.9 MPa angled |
| G2 | 3.0 mm | One-piece | 169.2 MPa | 1375.4 MPa | 85.45 MPa axial / 587.47 MPa angled |
| G3 | 3.5 mm | Two-piece (Morse) | 1593.3 MPa (cone) | 1330.2 MPa | 24.82 MPa axial / 123.6 MPa angled |

- Cancellous bone: 3–12 MPa axial, 12–24 MPa angled (G1 > G2 > G3)
- Cortical bone, angled load: G1 and G2 similar (≤3.5% apart); G1 391.8% higher than G3; all groups above the 50 MPa limit
- Mohr-Coulomb: least favorable for G1 under axial load and for G2 under angled load; G3 most favorable

**Clinical implication**: Extra-narrow one-piece implants (≤2.5 mm) are biomechanically risky under off-axis loading; narrow one-piece (3.0 mm) and Morse taper two-piece (3.5 mm) were judged adequate by the authors, although table values under angled load exceed the stated limits.

## Related Papers

- [[implants/short-narrow/cao-2023-titanium-zirconium-narrow-diameter-single-crown]] — clinical outcomes of narrow-diameter titanium/zirconia implants (complements this biomechanical FEA data)
- [[implants/full-arch/baki-2025-all-on-4-trefoil-five-implant-fea]] — FEA for full-arch implant designs, same Ansys methodology
- [[implants/full-arch/bilgi-ozyetim-2025-biomechanical-comparison-implant-inclinations]] — FEA of implant inclination effects on stress distribution
- [[implants/leblebicioglu-kurtulus-2022-fea-implant-design-bone-density-stress]] — FEA implant design and bone density stress interactions
