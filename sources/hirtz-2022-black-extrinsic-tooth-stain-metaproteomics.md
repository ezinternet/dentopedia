---
title: "Deciphering Black Extrinsic Tooth Stain Composition in Children Using Metaproteomics"
authors: Hirtz Christophe, Mannaa Atef Mahmoud, Moulis Estelle, Pible Olivier, O'Flynn Robin, Armengaud Jean, Jouffret Virginie, Lemaistre Camille, Dominici Gabriel, Martinez Alex Yahiaoui, Dunyach-Remy Catherine, Tiers Laurent, Lavigne Jean-Philippe, Tramini Paul, Goldsmith Marie-Christine, Lehmann Sylvain, Deville de Périère Dominique, Vialaret Jerome
year: 2022
doi: 10.1021/acsomega.1c04770
category: [caries]
source_collection: pubmed-text
full_text: true
pmid: "35309464"
pmcid: "PMC8928488"
source_url: https://pmc.ncbi.nlm.nih.gov/articles/PMC8928488/
text_path: /Users/oracleneo/llm-wiki/papers/hirtz-2022-black-extrinsic-tooth-stain-metaproteomics.txt
text_filename: hirtz-2022-black-extrinsic-tooth-stain-metaproteomics.txt
---

## Why Ingested

User-requested surveillance on Actinomyces and black stain. It measures proteins, not DNA, so it tests the Actinomyces account by an independent method. → [[caries/celik-2021-metagenomic-black-stain-permanent-dentition]]

## Three-line Summary

Metaproteomic (LC–MS/MS) comparison of black stain (BS) and ordinary dental plaque (DP) in French children, 47 BS vs 47 DP.

*Neisseria* (ratio 4.3), *Pseudopropionibacterium* (3.7), *Kingella* (3.2) and *Rothia* (2.1) were more abundant in BS, while *Leptotrichia*, *Selenomonas* and *Prevotella* were lower; Actinomyces was not among the genera that differed.

DMFT was lower with BS (4.8 vs 6.6, p < 0.05); the paper reports conflicting sample and genus totals, so its counts need caution.

## 세줄요약

프랑스 아동의 흑색착색 (Black Stain, BS) 47명과 일반 치태 (Dental Plaque, DP) 47명을 메타단백체 (metaproteomics, LC–MS/MS)로 비교.

BS에서 *Neisseria*(비 4.3)·*Pseudopropionibacterium*(3.7)·*Kingella*(3.2)·*Rothia*(2.1)가 많고 *Leptotrichia*·*Selenomonas*·*Prevotella*는 적었음; 방선균 (Actinomyces)은 차이 난 속에 없음.

DMFT는 BS군이 낮음(4.8 vs 6.6, p < 0.05); 논문 안에서 표본 수·속 수가 서로 달라 집계 수치는 주의.

## Key Quotes

- "two groups of plaque samples (47 BS vs 47 DP) were obtained" — Results
- "there were significant differences between DP and BS groups for 17 bacterial genera" — Results
- "showing a high prevalence of Rothia, Kingella, Neisseria, and Pseudopropionibacterium in black stain samples" — Abstract
- "The DMFT in children presenting BS (4.8 ± 4.6) was lower than that in DP children (6.6 ± 3.9)" — Discussion

## 1. Document Information

- **Journal**: ACS Omega 2022;7(10):8258-8267
- **DOI**: 10.1021/acsomega.1c04770
- **PMID**: 35309464
- **Institution**: Univ Montpellier / CHU Montpellier, Montpellier, France

## 2. Key Contributions

- Protein-level profile of black stain, independent of 16S primers
- Points to *Neisseria*, *Kingella*, *Rothia* and *Pseudopropionibacterium*, not Actinomyces
- Describes human proteins found only in one plaque type, including acidic proline-rich phosphoprotein only in ordinary plaque

## 3. Methodology and Architecture

- **Design**: cross-sectional, children paired by age ±2 years, Department of Pediatric Dentistry, Montpellier
- **Stain scoring**: Gasparetto criteria; 51.1% score 1, 31.9% score 2, 17.0% score 3
- **Assay**: LC–MS/MS; human proteins against Nextprot, bacterial against SwissProt; peptide FDR below 1%
- **Comparison**: taxon-to-spectrum matches per genus, t-test

## 4. Key Results and Benchmarks

| Outcome | Result |
|---|---|
| DMFT, BS vs DP | 4.83 ± 4.64 vs 6.64 ± 3.87 (p < 0.05) |
| Bacterial proteins identified | 1600 vs 2058 |
| Human proteins identified | 607 vs 582 |
| *Neisseria* ratio BS/DP | 4.3 (p = 0.003) |
| *Pseudopropionibacterium* | 3.7 (p = 0.002) |
| *Kingella* | 3.2 (p = 0.001) |
| *Rothia* | 2.1 (p = 0.001) |
| *Leptotrichia*; *Selenomonas* | 0.3; 0.3 (p = 0.001 each) |
| *Prevotella* | 0.4 (p = 0.003) |

## 5. Limitations and Future Work

- Genus totals conflict: 142 in the Results, 132 in the Discussion; the Discussion also cites 34 samples against 47 per group
- The text says 17 genera differ, while the table lists 20 [calc]
- No multiple-testing correction at genus level is described
- Database matching can misassign shared peptides, and environmental genera such as *Alcanivorax* are likely artefacts [inference]
- Cause of the stain is not tested

## 6. Related Work

- [[caries/celik-2021-metagenomic-black-stain-permanent-dentition]] — adult sequencing study also showing *Neisseria* and *Rothia*
- [[caries/chen-2021-microbial-profiles-caries-black-stain-primary]] — *Pseudopropionibacterium* and *Rothia* highest in stain, together with Actinomyces
- [[caries/li-2015-microbiota-black-stain-primary-dentition]] — 16S study with Actinomyces enrichment

## 7. Glossary

- **Metaproteomics**: identification of all proteins in a mixed community
- **TSM**: taxon-to-spectrum match, the abundance unit used here
- **PRP**: proline-rich protein, a salivary protein family
