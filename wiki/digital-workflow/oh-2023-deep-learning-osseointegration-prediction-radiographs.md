---
title: "Deep learning-based prediction of osseointegration of dental implants using plain radiography"
authors: Oh et al., Bong Chul Kim, Kwang Gi Kim
year: 2023
date: 2023-04-08
doi: 10.1186/s12903-023-02921-3
source: oh-2023-deep-learning-osseointegration-prediction-radiographs.md
category: [digital-workflow]
evidence_level: retrospective
pdf_path: /Users/oracleneo/llm-wiki/papers/oh-2023-deep-learning-osseointegration-prediction-radiographs.pdf
pdf_filename: oh-2023-deep-learning-osseointegration-prediction-radiographs.pdf
source_collection: external
tags: [deep-learning, AI, osseointegration, radiograph, panoramic, periapical, bone-integration, loading-timing]
---

## Three-line Summary

Retrospective deep learning study (BMC Oral Health 2023; 580 patients, 1,206 implants) in which seven models separated radiographs taken immediately after implant placement from radiographs taken after successful osseointegration was confirmed.

Mean accuracy was 0.799–0.836 and AUROC 0.890–0.922. The authors conclude that osseointegration can be predicted to some extent.

No failed or non-integrated implant was included at follow-up, so detection of failure was not tested. Nor was the method compared with ISQ or used to decide loading.

## 세줄요약

식립 직후 방사선 사진과 골유착 성공을 확인한 뒤의 사진을 일곱 가지 딥러닝 모델로 구분한 후향 연구(BMC Oral Health 2023; 580명, 1,206개).

평균 정확도는 0.799–0.836, AUROC는 0.890–0.922였다. 저자들은 골유착을 어느 정도 예측할 수 있다고 결론지었다.

추적 시점에 실패하거나 골유착되지 않은 임플란트가 없어 실패를 잡아내는지는 시험하지 못했다. ISQ와 비교하거나 부하 시기를 정하는 데 써 보지도 않았다.

## Summary

Retrospective deep learning study (BMC Oral Health 2023; 580 patients, 1,206 implants) in which seven models separated radiographs taken immediately after implant placement from radiographs taken after successful osseointegration was confirmed. Mean accuracy was 0.799–0.836 and AUROC 0.890–0.922. The authors conclude that osseointegration can be predicted to some extent.

## Results

- **Accuracy**: 0.799–0.836 (mean); single runs 0.702–0.896.
- **Sensitivity / specificity**: 0.811–0.833 / 0.780–0.857.
- **AUROC**: 0.890–0.922.

## Limitations

The two groups also differ in time since placement, and no failed implant was included, so the models may be recognising healing time. No ISQ comparison and no loading outcome.

## Related Papers
- [[digital-workflow/revilla-leon-2021-artificial-intelligence-implant-dentistry-sr]] — SR: AI success prediction 62.4–80.5%; context for this study
- [[digital-workflow/park-2023-deep-learning-implant-size-classification]] — DL for implant size from periapical; same modality
- [[endodontics/eal/versiani-2022-wireless-apex-locator-micro-ct-accuracy]] — ISQ comparison; related stability assessment
