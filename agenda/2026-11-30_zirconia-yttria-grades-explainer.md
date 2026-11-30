---
title: "3Y·4Y·5Y 지르코니아 — 미세구조→강도→투광성→다층 디스크 설명형 오버뷰 + 인터랙티브"
type: agenda
date: 2026-11-30
status: done
owner: 원장
priority: P2
tags: [zirconia, 3y-tzp, 4y-psz, 5y-psz, multilayer, explainer, interactive]
source_wiki:
  - wiki/dental-materials/zirconia/zhang-2017-novel-zirconia-materials-in-dentistry.md
  - wiki/dental-materials/zirconia/yan-2018-load-bearing-capacity-lithium-disilicate.md
  - wiki/dental-materials/zirconia/inokoshi-2023-layer-characteristics-strength-gradient-multilayered.md
  - wiki/dental-materials/zirconia/hergeroder-2022-testing-designs-flexural-strength-3ytzp-5ypsz.md
  - wiki/dental-materials/zirconia/nassary-zadeh-2018-flexural-strength-fracture-toughness-translucency.md
output_wiki:
  - wiki/overviews/zirconia-yttria-grades-microstructure-explainer.md
---

# Goal

SNS 카드뉴스(7컷, "zirconia is not one material")의 이해하기 쉬운 서사 — 이트리아 함량 → 입방정 비율 → 변태강화 → 강도 → 투광성 → 적응증 → 다층 디스크 — 를 위키가 보유한 논문만으로 재구성한다. 카드 수치를 보유 근거와 대조해 확인/불일치/근거공백으로 표시하고, 팀 교육용 배포 인터랙티브로 만든다.

# Input

- 2026-11-30 인제스트 5편 (source_wiki 참조) — 카드의 1차 인용 출처
- wiki/dental-materials/zirconia/cesar-2024-dental-zirconia-15years-material-processing.md — 세대별 강도·입방정 벤치마크
- wiki/dental-materials/zirconia/ban-2023-dental-zirconia-types-development-review.md — 이트리아 grade 체계
- wiki/prosthetic-materials/kui-2023-translucent-zirconia-fixed-prosthodontics-overview.md — grade별 적응증
- wiki/dental-materials/zirconia/kengtanyakich-2020-hydrothermal-degradation-cubic-translucent-zirconia.md — 입방정 >30% LTD 저항
- wiki/prosthetic-materials/waldecker-2026-multilayer-zirconia-rbfpd-load-bearing.md — 다층 블랭크 네스팅
- wiki/overviews/zirconia-types-clinical-selection.md — 자매 오버뷰(선택 의사결정; 중복 회피 기준)

# Output

- wiki/overviews/zirconia-yttria-grades-microstructure-explainer.md
- interactives/2026-11-30_zirconia-yttria-grades-explainer.html

# Done

- 오버뷰: 한국어 핵심요약 callout + 세줄요약(영/한) + FIG 1–7 축 + 카드 수치 대조표 + 근거 공백(ISO 6872 원문, Hannink 2000) 명시. lint 통과.
- 인터랙티브: 라이트 고정, PAGE_VERSION 캐시 블록, category `prosth`, source_wiki/agenda 백링크. operations-lint 통과. 모든 수치에 출처 라벨.

# Notes

- ISO 6872:2015 등급(≥300/≥500/≥800 MPa) 매핑은 위키에 원문이 없어 "카드 주장·미보유"로만 표기한다 (Rule #4).
