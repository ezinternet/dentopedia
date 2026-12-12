---
title: "치과 이물 흡인·삼킴 — 기도·식도 해부도 인터랙티브"
type: agenda
date: 2026-12-12
status: done
owner: 원장
priority: P2
tags: [foreign-body, aspiration, ingestion, anatomy, airway, esophagus, interactive]
source_wiki:
  - wiki/overviews/dental-foreign-body-aspiration-ingestion-overview.md
---

# Goal

치과에서 놓친 물건이 기도로 가는지 소화관으로 가는지, 해부 위치별로 무슨 일이 생기고 어떻게 관리하는지를 원장·위생사가 chairside에서 클릭해 볼 수 있도록, 기도·식도·소화관 해부 도식 위에 위키 근거(20편)를 얹은 인터랙티브로 배포한다.

# Input

- wiki/overviews/dental-foreign-body-aspiration-ingestion-overview.md — 종합 (2026-12-12 갱신 중)
- wiki/drug/medical-emergencies/ 의 이물 관련 20편 — 발생률(Huh 2022 series), 지침(Birk 2016 ESGE), 기도 코호트(Sehgal 2015, Toyama 2026, Fang 2015), 리뷰(Yadav 2015, Huh 2022 review, Umesan 2012, Lee 2025, Parolia 2009), 증례 7편

# Output

- interactives/2026-12-12_foreign-body-airway-esophagus-explorer.html

# Done Criteria

- [x] 해부 도식(구강·인두·후두·기관·기관지·폐·식도·위·십이지장·소장·대장) 새로 그림 — 외부 그림 복제 없음
- [x] 부위 클릭 → 무슨 일이 / 관리 / 근거 3탭, 모든 수치에 원자료·인용·파생·지침 태그
- [x] 보유 증례 핀 표시 (위치는 논문 기술 기준, 도식이라 축척 아님)
- [x] 놓쳤을 때 chairside 단계, 발생률(Huh series) 막대, 예방 목록(효과 측정 0편 명시)
- [x] frontmatter agenda/source_wiki 백링크, 라이트 고정, 캐시 버전 블록
- [x] 브라우저 동작 확인 후 status: done

# Notes / Decisions

- 2026-12-12: 증례 위치가 논문에 명시되지 않은 사례(Huh series 83세 치관 흡인 등)는 핀을 찍지 않고 본문에만 기술 — 위치를 지어내지 않기 위함.
- 2026-12-12: Tambakis 2023은 수감·정신과 집단의 의도적 삼킴이라 치과 적용 주의 문구와 함께만 표시.
- 2026-12-12 (v4): 대처·예방 서베일런스 9편 반영 → 29편. 질식 응급처치 근거 확실성 매우 낮음(Couper), 치과 보철물 기도 흡인의 연성 vs 경성 기관지내시경 논쟁(Ma·Eliçora vs Toyama), Hou 2016 원자료로 교체, Yang 2025 두 번째 분모, Hayashi 크기 절단값은 탐색적으로만, 러버댐 사용률(Madarati), 3D 프린팅 레진 영상 불가시(Niederau).

# References

- [[overviews/dental-foreign-body-aspiration-ingestion-overview]]
- 2026-12-12 (v5): Zachar·Varho·Hill 3편(초록만) 반영 → 32편 — 빈도 카드에 응급 비중·교정 설문, chairside에 Hill 의뢰 순서·Varho 관행 간극, 예방에 BLS 훈련·교정 위험 고지, 기관·위 패널에 Hill 입원 인용; Zachar 링크는 systemic-disease 경로
