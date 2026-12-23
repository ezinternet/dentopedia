---
title: "Dental black plaque: metagenomic characterization and comparative analysis with white-plaque"
authors: Veses Verónica, González-Torres Pedro, Carbonetto Belén, Del Mar Jovani-Sancho Mª, González-Martínez Raquel, Cortell-Ballester Isidoro, Sheth Chirag C
year: 2020
doi: 10.1038/s41598-020-72460-2
category: [caries]
source_collection: pubmed-text
full_text: true
pmid: "32994464"
pmcid: "PMC7525459"
source_url: https://pmc.ncbi.nlm.nih.gov/articles/PMC7525459/
text_path: /Users/oracleneo/llm-wiki/papers/veses-2020-dental-black-plaque-metagenomic-white-plaque.txt
text_filename: veses-2020-dental-black-plaque-metagenomic-white-plaque.txt
---

## Why Ingested

User-approved black stain surveillance. It adds a second adult microbiome dataset and an iron-related functional signal. → [[caries/celik-2021-metagenomic-black-stain-permanent-dentition]]

## Three-line Summary

16S rRNA comparison of black stain from 18 adults and white plaque from 9 adults without stain (Spain), all free of caries and periodontal disease.

Black stain had lower richness (p = 0.01); Actinobacteria were 3.46 times more abundant, but the leading genera were Capnocytophaga, Leptotrichia, Fusobacterium, Corynebacterium and Streptococcus, not Actinomyces.

Heme synthesis pathways were enriched only as a computer prediction from 16S data, so iron metabolism in the stain remains a hypothesis.

## 세줄요약

성인 흑색착색 (Black Stain, BS) 18명과 착색 없는 성인 9명의 백색 치태를 비교한 16S rRNA 연구(스페인); 모두 우식·치주질환 없음.

BS에서 종 풍부도가 낮고(p = 0.01) 방선균문 (Actinobacteria)이 3.46배 많았으나, 상위 속은 Capnocytophaga·Leptotrichia·Fusobacterium·Corynebacterium·Streptococcus로 방선균속 (Actinomyces)은 들지 않음.

헴 (Heme) 합성 경로 증가는 16S로부터의 컴퓨터 예측일 뿐이라, 착색 내 철 대사는 아직 가설.

## Key Quotes

- "The five most abundant genera in black stain were Capnocytophaga, Leptotrichia, Fusobacterium, Corynebacterium and Streptococcus." — Abstract
- "Amplicon sequencing results revealed higher microbial richness in white-plaque biofilm samples as compared to BS (p = 0.01 Fig. 2A)." — Results
- "we observe a statistically significant enrichment in the abundance of heme biosynthetic pathways in BS samples" — Results
- "Preliminary ICP-MS data from our group suggest that BS is also associated with high iron levels in supragingival BS (data not shown)." — Discussion

## 1. Document Information

- **Journal**: Sci Rep 2020;10(1):15962
- **DOI**: 10.1038/s41598-020-72460-2
- **PMID**: 32994464
- **Institution**: CEU Cardenal Herrera University, Valencia, Spain

## 2. Key Contributions

- Second adult sequencing dataset among the held papers
- Phylum-level rise of Actinobacteria without Actinomyces among the top five genera
- Predicted enrichment of heme synthesis pathways

## 3. Methodology and Architecture

- **Design**: cross-sectional, 27 adults (18 stain, 9 white plaque)
- **Sampling**: plastic curettes; no antibiotics or dental cleaning for 3 months
- **Sequencing**: 16S rRNA V3-V4
- **Function**: predicted with PICRUSt2, not measured

## 4. Key Results and Benchmarks

| Outcome | Result |
|---|---|
| Richness | lower in black stain (p = 0.01) |
| Evenness | no significant difference |
| Beta diversity | different (Permanova p = 0.001) |
| Actinobacteria, stain to white plaque | 3.46-fold |
| Proteobacteria, stain to white plaque | 2.34-fold |
| Top genus in stain | Capnocytophaga 11.7% (95% CI 10.0–13.4) |
| Genera that differed | 42 |

## 5. Limitations and Future Work

- Nine controls; one community per person
- The Discussion says evenness was lower, but the Results found no significant difference
- Predicted heme synthesis is not the same as iron uptake or pigment formation [inference]
- Everyone was caries-free, so the caries link cannot be tested
- The iron measurements are mentioned as 'data not shown', and the group's 2018 paper found no higher plaque iron

## 6. Related Work

- [[caries/celik-2021-metagenomic-black-stain-permanent-dentition]] — adult study with a similar set of genera
- [[caries/ortiz-lopez-2018-risk-factors-dental-black-plaque]] — same group: risk factors and iron levels
- [[caries/chen-2019-plaque-microbiome-extrinsic-black-stain-miseq]] — pediatric data without a diversity difference
- [[caries/zhang-2017-iron-black-extrinsic-tooth-stain-children]] — iron measurement and predicted functions in children
- [[caries/dong-2024-microbial-profiles-black-tooth-stain-review]] — review of the core microbiome idea

## 7. Glossary

- **Heme**: iron-containing ring molecule
- **PICRUSt2**: software that predicts gene functions from 16S data
- **Richness**: number of different taxa in a sample
