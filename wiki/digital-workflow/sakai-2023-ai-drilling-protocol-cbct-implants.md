---
title: "Development of artificial intelligence model for supporting implant drilling protocol decision making"
authors: Takahiko Sakai, Hefei Li, Tatsuki Shimada, Suzune Kita, Maho Iida, Chunwoo Lee, Tamaki Nakano, Satoshi Yamaguchi, Satoshi Imazato
year: 2023
date: 2023-08-25
doi: 10.2186/jpr.JPR_D_22_00053
source: sakai-2023-ai-drilling-protocol-cbct-implants.md
category: [digital-workflow]
evidence_level: retrospective
pdf_path: /Users/oracleneo/llm-wiki/papers/sakai-2023-ai-drilling-protocol-cbct-implants.pdf
pdf_filename: sakai-2023-ai-drilling-protocol-cbct-implants.pdf
source_collection: external
tags: [artificial-intelligence, AI, CBCT, drilling-protocol, bone-quality, primary-stability, LeNet-5, deep-learning]
---

## Three-line Summary

Study (J Prosthodont Res, online 2022) training a LeNet-5 network on 1,200 CBCT slices from 60 patients to classify which drilling protocol dentists had used: A, conventional with tapping; B, conventional without tapping; C, undersized.

Accuracy was about 93–94% and AUC 98.6–99.4%. The paper's text and table disagree on sensitivity (B 95.0 and C 85.0% in the text; both 91.3% in the table).

The images were taken after placement, and test slices came from the same 60 patients as training slices, which the authors say raised accuracy. Prediction before surgery has not been shown, and bone quality classes were not analysed.

## 세줄요약

60명의 CBCT 단면 1,200장으로 LeNet-5를 학습시켜 술자가 쓴 드릴링 방식을 분류한 연구(J Prosthodont Res, 온라인 2022). A는 탭 드릴을 쓴 통상 방식, B는 탭 없는 통상 방식, C는 언더사이즈 드릴링이다.

정확도는 93–94%, AUC는 98.6–99.4%였다. 민감도는 본문(B 95.0%, C 85.0%)과 표(둘 다 91.3%)가 다르다.

영상은 식립한 뒤의 것이고, 시험 단면이 학습에 쓴 같은 60명에서 나와 정확도가 높게 나왔다고 저자들도 적었다. 술전 예측은 입증되지 않았고 골질 등급별 분석도 없다.

## Summary

Study (J Prosthodont Res, online 2022) training a LeNet-5 network on 1,200 CBCT slices from 60 patients to classify which drilling protocol dentists had used: A, conventional with tapping; B, conventional without tapping; C, undersized. Accuracy was about 93–94% and AUC 98.6–99.4%. The paper's text and table disagree on sensitivity (B 95.0 and C 85.0% in the text; both 91.3% in the table).

## Results

| Protocol | AUC | Sensitivity (text) | Sensitivity (Table 2) |
|---|---|---|---|
| A | 98.6% | 97.5% | 97.5% |
| B | 98.6% | 95.0% | 91.3% |
| C | 99.4% | 85.0% | 91.3% |

## Limitations

- Post-placement images; no patient-level independent test set.
- Only successful cases; no comparison with clinicians.
- Bone density was not measured.

## Related Papers
- [[digital-workflow/revilla-leon-2021-artificial-intelligence-implant-dentistry-sr]] — SR on AI in implant dentistry
- [[implants/raghavan-2025-bone-density-implant-dentistry-review]] — bone density classification and drilling modifications
- [[implants/osseodensification/fontes-pereira-2023-osseodensification-osteotomy-alternative-sr]] — alternative drilling protocol (osseodensification)
