---
title: "Epidemiological and Microbiome Characterization of Black Tooth Stain in Preschool Children"
authors: Zhang Yu, Yu Rui, Zhan Jing-Yu, Cao Gui-Zhi, Feng Xi-Ping, Chen Xi
year: 2022
doi: 10.3389/fped.2022.751361
category: [caries]
source_collection: pubmed-text
full_text: true
pmid: "35155301"
pmcid: "PMC8826690"
source_url: https://pmc.ncbi.nlm.nih.gov/articles/PMC8826690/
text_path: /Users/oracleneo/llm-wiki/papers/zhang-2022-epidemiology-microbiome-black-tooth-stain-preschool.txt
text_filename: zhang-2022-epidemiology-microbiome-black-tooth-stain-preschool.txt
---

## Why Ingested

User-requested surveillance on Actinomyces and black stain. It splits Actinomyces by species: one marks the stain, while *A. naeslundii* marks stain-free controls. → [[caries/zheng-2023-oral-gut-microbiome-black-stain-caries]]

## Three-line Summary

Cross-sectional survey of 250 Shanghai preschool children (3–4 years) with nested 16S sequencing of caries-free children with (n = 21) and without (n = 48) black tooth stain (BTS).

BTS prevalence was 12.4%; *Actinomyces* sp._HMT_169 marked stained plaque, whereas *Actinomyces naeslundii* marked control plaque and fell as the number of stained teeth rose (r = −0.438, P < 0.001).

The genus label "Actinomyces" hides opposite species patterns; iron-transport functions were enriched in stained plaque, but these are predictions from 16S data and iron was not measured.

## 세줄요약

상하이 유치원생 250명(3–4세) 단면조사 + 무우식 아동 중 흑색착색 (Black Tooth Stain, BTS) 21명(n = 21)과 대조 48명(n = 48)의 16S 염기서열분석.

BTS 유병률 12.4%; 착색 치태의 표지는 *Actinomyces* sp._HMT_169였고, 방선균 *Actinomyces naeslundii*는 오히려 대조군 표지로 착색 치아 수가 늘수록 감소(r = −0.438, P < 0.001).

"방선균"이라는 속 이름 아래 종별로 반대 양상이 숨어 있음; 착색 치태에서 철 수송 기능이 많았으나 16S 기반 예측이며 철 농도는 측정하지 않음.

## Key Quotes

- "BTS was detected in 12.4% of participants, with a mean of 13.7 black-stained teeth." — Abstract
- "we found a high prevalence of Actinomyces naeslundii in supragingival plaque from the control group, whereas Actinomyces sp._HMT_169 was more prevalent in the BTS plaque" — Discussion
- "Actinomyces naeslundii (r = −0.438, P < 0.001)" — Results
- "we did not analyze the iron contents in BTS plaque and saliva in our participants" — Discussion
- "This cross-sectional study included 250 preschool children (3–4 years)" — Abstract

## 1. Document Information

- **Journal**: Front Pediatr 2022;10:751361
- **DOI**: 10.3389/fped.2022.751361
- **PMID**: 35155301
- **Institution**: Ninth People's Hospital, Shanghai Jiao Tong University School of Medicine, Shanghai, China

## 2. Key Contributions

- Separates Actinomyces species: HMT_169 with stain, *A. naeslundii* with controls
- Samples stained and unstained surfaces in the same children
- Links predicted ferric-iron transport functions to stained plaque
- Reports regular fluoride application and rare marmalade or honey intake with lower odds of BTS

## 3. Methodology and Architecture

- **Design**: cross-sectional survey, three kindergartens, multistage cluster sampling; nested case-control sequencing
- **Participants**: 250 examined; 21 BTS and 48 control children, all with dmft = 0 and mean VPI < 1
- **Samples**: saliva, unstained plaque and stained plaque in BTS children; saliva and plaque in controls (159 samples)
- **Assay**: 16S V3-V4 MiSeq, HOMD taxonomy, LEfSe (LDA > 3.0), FDR control, PICRUSt
- **Examiner reliability**: Cohen's kappa > 0.8

## 4. Key Results and Benchmarks

| Outcome | Result |
|---|---|
| BTS prevalence | 12.40% (31/250) |
| Visible plaque index, BTS vs control | 0.29 vs 0.47 (P = 0.003) |
| dmft | 1.1 vs 1.3 (P = 0.037) |
| dmfs | 2.1 vs 3.1 (P = 0.004) |
| Regular fluoride application, odds of BTS | OR 0.15 (95% CI 0.05–0.50) |
| Marmalade or honey at least daily | OR 7.23 (95% CI 0.83–62.97); overall P = 0.033 |
| Plaque richness (Chao), stained vs control | higher, P = 0.006 |
| Plaque diversity (Shannon) | lower, P = 0.007 |
| *A. naeslundii* vs number of stained teeth | r = −0.438, P < 0.001 |
| *P. fluorescens* vs number of stained teeth | r = 0.658, P < 0.001 |

## 5. Limitations and Future Work

- Lower plaque scores in BTS children confound the caries comparison [inference]
- The dmft difference is small, and odds-ratio intervals are wide
- Sequenced children were all caries-free, so caries-related patterns are not testable
- Stain severity and iron content were not analysed
- The Results text calls plaque structure differences "insignificant" while printing P = 0.002 (R = 0.197); the abstract calls them significant
- *P. fluorescens* is mainly an environmental organism, so contamination is possible [inference]

## 6. Related Work

- [[caries/heinrich-weltzien-2014-caries-microbiota-children-black-stain]] — PCR study with *A. naeslundii* higher in stain
- [[caries/chen-2019-plaque-microbiome-extrinsic-black-stain-miseq]] — sequencing study with *A. naeslundii* higher in stain
- [[caries/zheng-2023-oral-gut-microbiome-black-stain-caries]] — similar prevalence, 12.10%, in a larger survey
- [[caries/bai-2026-microbial-characteristics-extrinsic-black-stain]] — also links *Lautropia mirabilis* and iron genes to stain

## 7. Glossary

- **BTS**: black tooth stain
- **HMT**: Human Microbial Taxon number in the Human Oral Microbiome Database
- **VPI**: visible plaque index
- **PICRUSt**: software predicting functions from 16S data
