# 논쟁 레이더 백필 후보 — 2026-12-30

명시적 충돌 표현이 있으나 그 쌍에 `relations:` 타입 엣지(어떤 타입이든)도 `superseded_by:` 포인터도 없는 후보. **이 목록은 신호일 뿐 — 두 페이지를 읽고 판단해 엣지를 단다.**

**카드 읽는 법**: 각 카드는 `출발페이지 —[충돌유형·한글뜻]→ 대상페이지` 형태다. 아래에 (1) **근거 문장**(위키 본문에서 충돌 표현이 나온 실제 문장), (2) **양쪽 페이지의 `## 세줄요약`**(한국어)을 붙여, 페이지를 열지 않고도 두 논문이 각각 무엇을 주장하는지·정말 충돌하는지 한글로 판단할 수 있게 했다. 충돌 유형 한글뜻은 표현 매칭 기반 근사치이며, **최종 판단은 사람/LLM 몫**이다. (reinforces가 맞는 경우도 있으니 키워드를 그대로 엣지로 옮기지 말 것 — 2026-07-17 전수 검토에서 contradicts 계열로 지목된 122건 중 실제 contradicts는 1건이었다.)

**대상은 키워드에 가장 가까운 링크로 특정한다.** 같은 줄의 나머지 링크는 충돌 표현의 대상이라는 근거가 없어 Tier 2(`AMBIG→`)로 강등된다 — 버리지 않으니 진짜 대상이 강등됐다면 Tier 2에서 찾을 수 있다.

- Tier 1 (대상 지목됨, actionable): **1**
- Tier 2 (대상 불명/soft, review): **476**
- (억제됨) 이미 typed 엣지·supersession 포인터가 있어 제외: **410** · 부정문 제외: **261** · 검토·불필요 대장: **411** · 동일 줄 비최근접으로 Tier 2 강등: **40**

## Tier 1 — 판단 후 엣지 달 후보 (page → 지목된 target)

### drug/mronj

- `mronj`  —[in contrast to · 대조]→  **`kivela-rajamaki-2026-actinomyces-mronj-vs-non-medication-osteonecrosis`**
  - **근거 문장**: | [[kivela-rajamaki-2026-actinomyces-mronj-vs-non-medication-osteonecrosis|Actinomyces lesions and acute inflammation predominate in osteonecrosis of the jaw associated with osteoclast-suppressing therapy in contrast to non-medication-related osteonecrosis]] |
  - ▸ 출발(`mronj`) 세줄: **분야**: 전신질환·약물·MRONJ **수록 논문**: 29편 **하위 카테고리**: 없음
  - ▸ 대상(`kivela-rajamaki-2026-actinomyces-mronj-vs-non-medication-osteonecrosis`) 세줄: 약물관련악골괴사 (Medication-Related Osteonecrosis of the Jaw, MRONJ) 98명과 다른 원인의 악골괴사 93명의 골 생검을 비교한 핀란드 단일기관 후향연구(2002~2020). 방선균 (Actinomyces) 집락은 85% 대 51%(보정 OR 3.469, 95% CI 1.478~8.141)로 대부분 괴사골에 붙어 있었고, MRONJ에서 급성 염증이 더 많음. 비약물성 괴사도 절반이 양성이므로 MRONJ에 특이적이지 않으며, 이 설계로는 원인과 집락화를 구분할


## Tier 2 — 대상 식별 필요 / soft signal (review only)

- `악골-낭종-분류` [oral-surgery] (HIGH-no-target, '반론' · 반론)
  - **근거 문장**: WHO 2005판은 OKC를 keratocystic odontogenic tumor(KCOT)로 종양 분류했으나, 2017판에서 다시 낭종으로 환원했다. PTCH1 돌연변이·높은 재발률은 종양 성격을 지지하고, 처치 반응 패턴은 낭종 거동에 더 가깝다는 반론이 공존. [근거강함: Barrios-Garay et al., 2021, DOI: https://doi.org/10.4317/jced.58764] 현재 합의 없음.
  - ▸ 출발(`악골-낭종-분류`) 세줄: 악골 낭종(Jaw Cyst)은 WHO 2022 5판 분류에 따라 치성·비치성·위낭종으로 대분류되며, 치성 낭종이 가장 흔하다(방사선 낭종 > 함치성 낭종 > 치성 각화낭종). 대규모 역학 데이터(n=19,352, 50년)에서도 이 순위가 확인됐다. 각 낭종은 기원 상피와 필수 선행 조건이 다르다: 방사선 낭종(Radicular Cyst)은 비생활치+말라쎄 상피 잔사, 함치성 낭종(Dentigerous Cyst)은 미맹출치+축소 법랑기, 치성 각화낭종(Odontogenic Keratocyst, OK

- `christopoulou-2022-intraoral-scanners-orthodontics-critical-review` [digital-workflow] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: Accuracy and duration results across the included studies were contradictory — some found IOS as accurate as alginate, others found conventional impressions significantly more precise, with no consistent time advantage either way; patients generally preferred digital scanning and reported reduced gag reflex (two studies found 100% patient preference for IOS), but operator experience/learning curve
  - ▸ 출발(`christopoulou-2022-intraoral-scanners-orthodontics-critical-review`) 세줄: 서술적 critical review(7개 DB, inception–2020.10 전수검색 + 회색문헌 손검색; PRISMA·PROSPERO 없음, 비뚤림위험 평가 없음): 교정과(orthodontics) 임상시험을 대상으로 구강스캐너(Intraoral Scanner, IOS)의 정확도·재현성·소요시간·환자 편의/선호·술자 경험을 재래식(알지네이트/PVS) 인상과 비교 종합. 포함 연구 간 정확도·소요시간 결과가 상충 — 일부는 IOS가 알지네이트만큼 정확하다 했고, 다른 연구는 재래식 인상이 유의

- `christopoulou-2022-intraoral-scanners-orthodontics-critical-review` [digital-workflow] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: 포함 연구 간 정확도·소요시간 결과가 상충 — 일부는 IOS가 알지네이트만큼 정확하다 했고, 다른 연구는 재래식 인상이 유의하게 더 정밀하다 했으며, 시간 면에서도 일관된 우위가 없었음; 환자는 대체로 디지털 스캔을 선호하고 구역반사 감소를 보고했음(두 연구에서 환자 선호도 100%), 다만 술자 경험·학습곡선이 결과에 영향을 미치는 주요하지만 충분히 규명되지 않은 교란변수로 반복 확인됨.
  - ▸ 출발(`christopoulou-2022-intraoral-scanners-orthodontics-critical-review`) 세줄: 서술적 critical review(7개 DB, inception–2020.10 전수검색 + 회색문헌 손검색; PRISMA·PROSPERO 없음, 비뚤림위험 평가 없음): 교정과(orthodontics) 임상시험을 대상으로 구강스캐너(Intraoral Scanner, IOS)의 정확도·재현성·소요시간·환자 편의/선호·술자 경험을 재래식(알지네이트/PVS) 인상과 비교 종합. 포함 연구 간 정확도·소요시간 결과가 상충 — 일부는 IOS가 알지네이트만큼 정확하다 했고, 다른 연구는 재래식 인상이 유의

- `christopoulou-2022-intraoral-scanners-orthodontics-critical-review` [digital-workflow] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: This is a self-labeled "critical review" (not a formal systematic review) that searched seven databases (PubMed, CENTRAL, Cochrane Reviews, Scopus, Web of Science, Clinical Trials, Proquest) from inception to October 2020, plus hand-searched gray literature, to synthesize orthodontic clinical trials on intraoral scanner (IOS) performance. It covers accuracy, reproducibility, duration, patients' ti
  - ▸ 출발(`christopoulou-2022-intraoral-scanners-orthodontics-critical-review`) 세줄: 서술적 critical review(7개 DB, inception–2020.10 전수검색 + 회색문헌 손검색; PRISMA·PROSPERO 없음, 비뚤림위험 평가 없음): 교정과(orthodontics) 임상시험을 대상으로 구강스캐너(Intraoral Scanner, IOS)의 정확도·재현성·소요시간·환자 편의/선호·술자 경험을 재래식(알지네이트/PVS) 인상과 비교 종합. 포함 연구 간 정확도·소요시간 결과가 상충 — 일부는 IOS가 알지네이트만큼 정확하다 했고, 다른 연구는 재래식 인상이 유의

- `christopoulou-2022-intraoral-scanners-orthodontics-critical-review` [digital-workflow] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: - Documents genuinely contradictory accuracy findings: e.g., Lythos digital models were reported as accurate as conventional impressions for occlusal/linear measurements, while other trials found conventional materials significantly more precise than digital; maxillary scans were reported less accurate than mandibular scans.
  - ▸ 출발(`christopoulou-2022-intraoral-scanners-orthodontics-critical-review`) 세줄: 서술적 critical review(7개 DB, inception–2020.10 전수검색 + 회색문헌 손검색; PRISMA·PROSPERO 없음, 비뚤림위험 평가 없음): 교정과(orthodontics) 임상시험을 대상으로 구강스캐너(Intraoral Scanner, IOS)의 정확도·재현성·소요시간·환자 편의/선호·술자 경험을 재래식(알지네이트/PVS) 인상과 비교 종합. 포함 연구 간 정확도·소요시간 결과가 상충 — 일부는 IOS가 알지네이트만큼 정확하다 했고, 다른 연구는 재래식 인상이 유의

- `christopoulou-2022-intraoral-scanners-orthodontics-critical-review` [digital-workflow] (HIGH-no-target, 'Contradict' · 반박·충돌)
  - **근거 문장**: | Accuracy | Contradictory across studies — some show IOS as accurate as alginate; others show conventional impressions significantly more precise. Maxillary scans less accurate than mandibular. |
  - ▸ 출발(`christopoulou-2022-intraoral-scanners-orthodontics-critical-review`) 세줄: 서술적 critical review(7개 DB, inception–2020.10 전수검색 + 회색문헌 손검색; PRISMA·PROSPERO 없음, 비뚤림위험 평가 없음): 교정과(orthodontics) 임상시험을 대상으로 구강스캐너(Intraoral Scanner, IOS)의 정확도·재현성·소요시간·환자 편의/선호·술자 경험을 재래식(알지네이트/PVS) 인상과 비교 종합. 포함 연구 간 정확도·소요시간 결과가 상충 — 일부는 IOS가 알지네이트만큼 정확하다 했고, 다른 연구는 재래식 인상이 유의

- `christopoulou-2022-intraoral-scanners-orthodontics-critical-review` [digital-workflow] (HIGH-no-target, 'Contradict' · 반박·충돌)
  - **근거 문장**: | Duration | Contradictory overall; alginate chairside time typically shorter than digital in most studies; powder-free next-gen scanners reduce both chairside and processing time. |
  - ▸ 출발(`christopoulou-2022-intraoral-scanners-orthodontics-critical-review`) 세줄: 서술적 critical review(7개 DB, inception–2020.10 전수검색 + 회색문헌 손검색; PRISMA·PROSPERO 없음, 비뚤림위험 평가 없음): 교정과(orthodontics) 임상시험을 대상으로 구강스캐너(Intraoral Scanner, IOS)의 정확도·재현성·소요시간·환자 편의/선호·술자 경험을 재래식(알지네이트/PVS) 인상과 비교 종합. 포함 연구 간 정확도·소요시간 결과가 상충 — 일부는 IOS가 알지네이트만큼 정확하다 했고, 다른 연구는 재래식 인상이 유의

- `christopoulou-2022-intraoral-scanners-orthodontics-critical-review` [digital-workflow] (HIGH-far→singh-2025-intraoral-scanners-accuracy-umbrella-review, 'contradict' · 반박·충돌)
  - **근거 문장**: - [[digital-workflow/singh-2025-intraoral-scanners-accuracy-umbrella-review]] — later umbrella review (10 SRs, sr+ma) reaching more decisive conclusions on device ranking (TRIOS 3/Primescan highest full-arch accuracy) and time/comfort advantages than this 2022 review's "contradictory, more research needed" stance on the same questions; adjudicated 2026-09-04 as **not** a supersession — different q
  - ▸ 출발(`christopoulou-2022-intraoral-scanners-orthodontics-critical-review`) 세줄: 서술적 critical review(7개 DB, inception–2020.10 전수검색 + 회색문헌 손검색; PRISMA·PROSPERO 없음, 비뚤림위험 평가 없음): 교정과(orthodontics) 임상시험을 대상으로 구강스캐너(Intraoral Scanner, IOS)의 정확도·재현성·소요시간·환자 편의/선호·술자 경험을 재래식(알지네이트/PVS) 인상과 비교 종합. 포함 연구 간 정확도·소요시간 결과가 상충 — 일부는 IOS가 알지네이트만큼 정확하다 했고, 다른 연구는 재래식 인상이 유의

- `christopoulou-2022-intraoral-scanners-orthodontics-critical-review` [digital-workflow] (HIGH-far→vitai-2023-intraoral-scanner-complete-arch-sr-network-ma, 'contradict' · 반박·충돌)
  - **근거 문장**: - [[digital-workflow/vitai-2023-intraoral-scanner-complete-arch-sr-network-ma]] — SR + network meta-analysis giving a device-ranked, quantified account of complete-arch accuracy and arch-extension error accumulation, where this 2022 review only reports individual-study-level contradictions without a pooled ranking.
  - ▸ 출발(`christopoulou-2022-intraoral-scanners-orthodontics-critical-review`) 세줄: 서술적 critical review(7개 DB, inception–2020.10 전수검색 + 회색문헌 손검색; PRISMA·PROSPERO 없음, 비뚤림위험 평가 없음): 교정과(orthodontics) 임상시험을 대상으로 구강스캐너(Intraoral Scanner, IOS)의 정확도·재현성·소요시간·환자 편의/선호·술자 경험을 재래식(알지네이트/PVS) 인상과 비교 종합. 포함 연구 간 정확도·소요시간 결과가 상충 — 일부는 IOS가 알지네이트만큼 정확하다 했고, 다른 연구는 재래식 인상이 유의

- `ku-2022-accuracy-dental-implant-placement-computer-guided` [digital-workflow] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: Retrospective, single centre, 34 patients. The flapped/flapless split is by clinical necessity, not randomization, and the two subgroups differ in age and primary stability — so "flapless is more accurate" is not a clean causal claim. The paper's group labeling contradicts itself between abstract and tables, which will trip readers who skim. Deviation measurement blinding is not described. The 42.
  - ▸ 출발(`ku-2022-accuracy-dental-implant-placement-computer-guided`) 세줄: CBCT 중첩을 이용한 후향 코호트 (BMC Oral Health 2022;22:8, 분당서울대; 환자 34명·임플란트 89개, 평균 17.3개월): 계획 대비 실제 임플란트 위치 편차 측정. 가이드 사용군 2.69 ± 1.00 mm·5.52 ± 2.80° vs 가이드 포기군(38개, 42.7%) 14.53 ± 6.64 mm·11.75 ± 4.39°; 가이드군 내에서 무피판 (Flapless)이 유피판 (Flapped)보다 정확 (2.22 vs 3.18 mm, P<0.001; 4.27° vs 6.

- `saad-2024-reliability-of-the-digital-functionally` [digital-workflow] (HIGH-no-target, 'refut' · 반증)
  - **근거 문장**: This randomized clinical trial (NCT06272474) evaluated a novel digital workflow integrating lateral mandibular excursion recording via intraoral scanner (IOS) into CAD software to pre-emptively eliminate occlusal interferences in monolithic zirconia crowns before milling. Each of 13 patients received both a reference crown (Group I, adjusted for static occlusion only via buccal bite record) and a 
  - ▸ 출발(`saad-2024-reliability-of-the-digital-functionally`) 세줄: 협측 교합기록만 사용한 군(Group I)과 협측+IOS 측방 교합기록(환자특이운동, PSM)을 함께 사용한 군(Group II)을 환자 내 비교 무작위임상시험(n=13)으로 평가하였다. Group II는 측방 편심 운동 최대압력(20.62 ± 3.38% vs 26.00 ± 4.95%, p<0.0001)과 최대교두감합위(MI) 압력(7.23 vs 8.08%, p=0.001) 모두 유의하게 낮았으며 크라운 부피도 유의하게 작았다. 밀링 전 디지털 기능적발생경로(Digital FGP) 기법은 편심 교

- `saad-2024-reliability-of-the-digital-functionally` [digital-workflow] (HIGH-no-target, 'refut' · 반증)
  - **근거 문장**: Null hypothesis ("no significant difference between groups") was **refuted**.
  - ▸ 출발(`saad-2024-reliability-of-the-digital-functionally`) 세줄: 협측 교합기록만 사용한 군(Group I)과 협측+IOS 측방 교합기록(환자특이운동, PSM)을 함께 사용한 군(Group II)을 환자 내 비교 무작위임상시험(n=13)으로 평가하였다. Group II는 측방 편심 운동 최대압력(20.62 ± 3.38% vs 26.00 ± 4.95%, p<0.0001)과 최대교두감합위(MI) 압력(7.23 vs 8.08%, p=0.001) 모두 유의하게 낮았으며 크라운 부피도 유의하게 작았다. 밀링 전 디지털 기능적발생경로(Digital FGP) 기법은 편심 교

- `yildirim-2026-cbct-earr-clear-aligner-vs-fixed-sr-ma` [orthodontics/clear-aligner] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: - Contextualizes the apparent contradiction with Bespalez-Neto 2026 RCT (no CA-vs-FA difference): heterogeneous case selection, smaller RCT power, and different measurement methods (AI-3D volumetric surface vs. linear CBCT landmark) account for the discordance rather than true biological contradiction.
  - ▸ 출발(`yildirim-2026-cbct-earr-clear-aligner-vs-fixed-sr-ma`) 세줄: - SR+MA (PROSPERO CRD420261320269; CBCT 전용 비교연구 6편; 392명): 투명교정 (Clear Aligner) vs 고정식 교정장치 간 외부 치근단 흡수 (External Apical Root Resorption, EARR) — CBCT 선형 계측만 포함. - 메타분석 MD = −0.50 mm (95% CI −0.79~−0.21; p<0.001; I²=60.8%) CA 우위; 비발치/혼합 하위군 (k=5) MD = −0.41 mm; 민감도 분석 (Leave-one-

- `kaabi-2024-pulp-stones-unerupted-teeth-cbct` [endodontics/anatomy] (SOFT→almadhoon-2022-pulp-stones-cardiovascular-renal-disease-sr-ma, 'unlike' · 다름)
  - **근거 문장**: - [[endodontics/anatomy/almadhoon-2022-pulp-stones-cardiovascular-renal-disease-sr-ma]] — SR/MA of stone association with cardiovascular and renal disease; disease-specific, unlike the yes/no label here
  - ▸ 출발(`kaabi-2024-pulp-stones-unerupted-teeth-cbct`) 세줄: 후향적 단일기관 CBCT 연구(King Saud University, 사우디 인구집단): 턱 스캔 644건(상악 322, 하악 322; 완전 미맹출 영구치 975개; 환자 연령 15-76세)에서 치수결석 (Pulp Stones, PS) 여부를 평가. 치수결석은 악궁의 24.2%(156/644), 치아의 18.6%(181/975)에서 관찰되었고, 치아 단위 유병률은 연령에 따라 증가(15-25세 14.0% 대 45세 초과 38.6%, p = 0.000), 전신질환 (30.5% 대 16.3%, p =
  - ▸ 대상(`almadhoon-2022-pulp-stones-cardiovascular-renal-disease-sr-ma`) 세줄: 원저 19편(2021년 6월까지 검색)을 대상으로 치수결석 (Pulp Stones, PS)과 심혈관질환 (Cardiovascular Disease, CVD)·신결석 (Renal Stones, RS)의 연관성을 본 체계적 문헌고찰+메타분석. PS는 CVD와 연관(OR 3.35; 95% CI 1.91-5.89; I2 = 65%)되었으나 RS와는 연관이 없었고, 40세 초과 환자에서 CVD 연관성이 더 컸다(OR 8.78; 95% CI 3.64-21.17; I2 = 0%). 초록만 확인된 관찰연구 합산

- `nudel-2021-secondary-dentin-formation-attrition-microct` [endodontics/anatomy] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: Secondary dentin (SD) is laid down by the same odontoblasts that formed primary dentin (PD), from apex closure throughout life, and is distinguished from PD mainly by a shift in tubule direction. Tertiary (reparative) dentin, formed by odontoblasts or odontoblast-like cells in response to caries or restorative procedures, is a separate, unorganized product, although the minute histological differe
  - ▸ 출발(`nudel-2021-secondary-dentin-formation-attrition-microct`) 세줄: 생체 외 마이크로CT 연구: Hamann-Todd 인골 컬렉션의 50-60세 남성(평균 55 ± 3세) 하악 소구치 30개(개체당 1개), 교합면 마모도(Molnar 척도, 반등급 포함) 1.5-6(평균 3.4 ± 1.1). 2차 상아질 (Secondary Dentin, SD)은 마모 정도와 무관하게 30개 중 24개에서 백악법랑경계 (Cementoenamel Junction, CEJ) 하방의 근심·원심면에서 가장 두꺼워졌고(협·설측 대비 p < 0.001), 최대 SD/PD 비는 교합면 마모와 

- `ishizaki-2026-clinical-significance-anatomical-considerations-apical-patency` [endodontics/shaping] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: > - 최신 메타분석에 따르면 개통성은 술후 통증을 오히려 완화할 수 있으나, 개별 연구 간 증거는 여전히 상충된다.
  - ▸ 출발(`ishizaki-2026-clinical-significance-anatomical-considerations-apical-patency`) 세줄: 종합 리뷰(Comprehensive Review, 비체계적) — 근단 개통성(Apical Patency)의 임상적 의의, 술후 통증(Postoperative Pain)과의 상관관계, 해부학적 고려사항, 협상(Negotiation) 기구·모터 키네마틱스(Motor Kinematics)를 기존 메타분석·임상연구 근거로 종합 검토. 최신 메타분석에 따르면 개통성은 술후 통증을 오히려 완화할 수 있으나(Apical Patency가 통증 악화가 아닌 감소), 개별 연구 간 증거는 여전히 상충 — 사전 CB

- `ishizaki-2026-clinical-significance-anatomical-considerations-apical-patency` [endodontics/shaping] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: 최신 메타분석에 따르면 개통성은 술후 통증을 오히려 완화할 수 있으나(Apical Patency가 통증 악화가 아닌 감소), 개별 연구 간 증거는 여전히 상충 — 사전 CBCT는 MB2 근관 등 복잡 해부학 확인에 필수, 특수 NiTi 파일과 왕복형(Reciprocating) 모터 키네마틱스가 활주로(Glide Path) 형성 예측가능성을 높인다.
  - ▸ 출발(`ishizaki-2026-clinical-significance-anatomical-considerations-apical-patency`) 세줄: 종합 리뷰(Comprehensive Review, 비체계적) — 근단 개통성(Apical Patency)의 임상적 의의, 술후 통증(Postoperative Pain)과의 상관관계, 해부학적 고려사항, 협상(Negotiation) 기구·모터 키네마틱스(Motor Kinematics)를 기존 메타분석·임상연구 근거로 종합 검토. 최신 메타분석에 따르면 개통성은 술후 통증을 오히려 완화할 수 있으나(Apical Patency가 통증 악화가 아닌 감소), 개별 연구 간 증거는 여전히 상충 — 사전 CB

- `ishizaki-2026-clinical-significance-anatomical-considerations-apical-patency` [endodontics/shaping] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: Regarding the contentious relationship between patency and postoperative pain, the review notes that recent meta-analyses suggest patency may actually alleviate discomfort intensity — a finding that contradicts longstanding clinical anxiety about patency maneuvers causing flare-ups. However, the evidence across individual studies remains conflicting, and the authors call for further RCTs with stan
  - ▸ 출발(`ishizaki-2026-clinical-significance-anatomical-considerations-apical-patency`) 세줄: 종합 리뷰(Comprehensive Review, 비체계적) — 근단 개통성(Apical Patency)의 임상적 의의, 술후 통증(Postoperative Pain)과의 상관관계, 해부학적 고려사항, 협상(Negotiation) 기구·모터 키네마틱스(Motor Kinematics)를 기존 메타분석·임상연구 근거로 종합 검토. 최신 메타분석에 따르면 개통성은 술후 통증을 오히려 완화할 수 있으나(Apical Patency가 통증 악화가 아닌 감소), 개별 연구 간 증거는 여전히 상충 — 사전 CB

- `ishizaki-2026-clinical-significance-anatomical-considerations-apical-patency` [endodontics/shaping] (HIGH-no-target, 'conflicting evidence' · 상충 결과)
  - **근거 문장**: 3. **Pain–patency relationship**: Synthesizes conflicting evidence from recent meta-analyses, showing the relationship is more nuanced than the traditional fear that patency increases postoperative pain.
  - ▸ 출발(`ishizaki-2026-clinical-significance-anatomical-considerations-apical-patency`) 세줄: 종합 리뷰(Comprehensive Review, 비체계적) — 근단 개통성(Apical Patency)의 임상적 의의, 술후 통증(Postoperative Pain)과의 상관관계, 해부학적 고려사항, 협상(Negotiation) 기구·모터 키네마틱스(Motor Kinematics)를 기존 메타분석·임상연구 근거로 종합 검토. 최신 메타분석에 따르면 개통성은 술후 통증을 오히려 완화할 수 있으나(Apical Patency가 통증 악화가 아닌 감소), 개별 연구 간 증거는 여전히 상충 — 사전 CB

- `de-rosa-2020-cbct-texture-periapical-cyst-granuloma` [endodontics/diagnosis] (HIGH-no-target, 'counterpoint' · 반대 논점)
  - **근거 문장**: CBCT texture analysis (gray level co-occurrence matrix) approach to cyst/granuloma differentiation — provides a positive-result counterpoint to AlMadi 2020 (grey density AUC 0.44, fails) and a mechanistic complement to Pitcher 2017 (volume-based decision tree). Establishes that *what* you measure on CBCT matters: simple grey density fails, but spatial texture parameters succeed at AUC 81.2%. Core 
  - ▸ 출발(`de-rosa-2020-cbct-texture-periapical-cyst-granuloma`) 세줄: 단면연구 (상파울루대 + 예테보리대, Heliyon 2020): 생검 확진 치근단 병소 25개(치근단낭종 14, 육아종 11), Planmeca ProMax 3D CBCT (복셀 200μm, FOV 6cm), MaZda 소프트웨어로 Haralick 회색조 공발생 행렬(GLCM) 질감 분석. 5개 파라미터(각도 2차 모멘트·제곱합·평균합·대비·상관) 유의 감별; 최고 AUC 81.2%(각도 2차 모멘트 >0.10 → 낭종, 민감도 100%, 특이도 54.5%). 치근단낭종은 상피세포 액화 괴사로 균

- `almadi-2020-cbct-grey-density-periapical-lesion` [endodontics/diagnosis] (HIGH-no-target, '대비되는' · 대비)
  - **근거 문장**: CBCT 회색조 밀도로 낭종 여부를 추정하는 임상 관행은 근거가 없음; 병소 용적 기반 접근(Pitcher 2017)과 대비되는 중요한 부정 결과.
  - ▸ 출발(`almadi-2020-cbct-grey-density-periapical-lesion`) 세줄: 단면 진단정확도 연구 (n=57, 생검 표준, King Saud 대학교): CBCT 조정 회색조 밀도값으로 치근단 낭종/고형 병소 감별 — AUC 0.44 (P=0.45), chance 수준. 측정 신뢰도는 excellent; 실패는 측정 오차가 아니라 현재 CBCT 해상도에서 회색조 밀도가 낭종/육아종의 조직 차이를 인코딩하지 않는 근본적 한계. CBCT 회색조 밀도로 낭종 여부를 추정하는 임상 관행은 근거가 없음; 병소 용적 기반 접근(Pitcher 2017)과 대비되는 중요한 부정 결과.

- `almadi-2020-cbct-grey-density-periapical-lesion` [endodontics/diagnosis] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: - Directly contradicts any clinical assumption that "darker" or "lighter" lesions on CBCT indicate cyst vs granuloma
  - ▸ 출발(`almadi-2020-cbct-grey-density-periapical-lesion`) 세줄: 단면 진단정확도 연구 (n=57, 생검 표준, King Saud 대학교): CBCT 조정 회색조 밀도값으로 치근단 낭종/고형 병소 감별 — AUC 0.44 (P=0.45), chance 수준. 측정 신뢰도는 excellent; 실패는 측정 오차가 아니라 현재 CBCT 해상도에서 회색조 밀도가 낭종/육아종의 조직 차이를 인코딩하지 않는 근본적 한계. CBCT 회색조 밀도로 낭종 여부를 추정하는 임상 관행은 근거가 없음; 병소 용적 기반 접근(Pitcher 2017)과 대비되는 중요한 부정 결과.

- `keshvad-2003-comparison-of-the-replicability-of` [complete-denture] (SOFT→huang-2026-evaluation-of-condylar-position-displacement, 'whereas' · 반면(대조))
  - **근거 문장**: - [[complete-denture/huang-2026-evaluation-of-condylar-position-displacement]] — complementary question: this study measures *repeatability* of CR records over time, whereas the 2026 SR+MA measures CR–MIP condylar displacement against a common MIP reference; no typed relation asserted (different outcome and reference frame).
  - ▸ 출발(`keshvad-2003-comparison-of-the-replicability-of`) 세줄: 생체내(in-vivo) 술식비교 연구, 건강한 성인 14명(남 7명·여 7명, 평균 연령 26.61 +/- 4.20세)에서 중심위(Centric Relation, CR) 기록법 3가지 — 지그(Jig)를 이용한 양수조작(Bimanual Manipulation), 지그를 이용한 턱끝유도(Chin-Point Guidance), 고딕아치 추적(Gothic Arch Tracing) — 의 재현성을 교합기(Articulator, Denar D4A)에 장착한 기계적 3차원(3-Dimensional, 3D) 
  - ▸ 대상(`huang-2026-evaluation-of-condylar-position-displacement`) 세줄: 체계적 문헌고찰·단일군 메타분석(1994~2024년 횡단면 연구 12편, 1693편 스크리닝)이 최대교두감합위(Maximum Intercuspation Position, MIP)를 공통 기준으로 턱끝유도(Chin-Point Guidance, CPG)·양수조작(Bimanual Manipulation, BM)·로스 파워 중심위 기록(Roth's Power-Centric bite registration, PCR)·고딕아치 추적자(Gothic Arch tracer, GA)·능동운동(Active Movem

- `keshvad-2003-comparison-of-the-replicability-of` [complete-denture] (SOFT→huang-2026-evaluation-of-condylar-position-displacement, 'whereas' · 반면(대조))
  - **근거 문장**: Supplies the original three-method head-to-head dataset behind the centric-relation (CR) technique evidence we already hold: the de Moraes Melo Neto 2021 SR lists a "Keshvad & Winstanley" study (n = 14, bimanual > chin-point) among its six included studies — matching this paper's author pair and sample size — so this page contributes the primary data, including a Gothic-arch arm, that the SR summa
  - ▸ 출발(`keshvad-2003-comparison-of-the-replicability-of`) 세줄: 생체내(in-vivo) 술식비교 연구, 건강한 성인 14명(남 7명·여 7명, 평균 연령 26.61 +/- 4.20세)에서 중심위(Centric Relation, CR) 기록법 3가지 — 지그(Jig)를 이용한 양수조작(Bimanual Manipulation), 지그를 이용한 턱끝유도(Chin-Point Guidance), 고딕아치 추적(Gothic Arch Tracing) — 의 재현성을 교합기(Articulator, Denar D4A)에 장착한 기계적 3차원(3-Dimensional, 3D) 
  - ▸ 대상(`huang-2026-evaluation-of-condylar-position-displacement`) 세줄: 체계적 문헌고찰·단일군 메타분석(1994~2024년 횡단면 연구 12편, 1693편 스크리닝)이 최대교두감합위(Maximum Intercuspation Position, MIP)를 공통 기준으로 턱끝유도(Chin-Point Guidance, CPG)·양수조작(Bimanual Manipulation, BM)·로스 파워 중심위 기록(Roth's Power-Centric bite registration, PCR)·고딕아치 추적자(Gothic Arch tracer, GA)·능동운동(Active Movem

- `sharma-2022-periotome-piezotome-endodontic-extraction` [oral-surgery] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: > [!warning] The paper contradicts itself on immediate marginal bone loss: the figures here (piezotome 0.083 vs periotome 0.543 mm) match its full-text table, but the abstract's results sentence states significantly **more** marginal bone loss with the piezotome. Do not base a bone-preservation choice on this outcome.
  - ▸ 출발(`sharma-2022-periotome-piezotome-endodontic-extraction`) 세줄: 이중맹검 RCT (n=100, 근관치료 실패 단근치): 치주인대 분리기 (Periotome) vs 피에조톰 최소외상 발치 비교. 치주인대 분리기 (Periotome) 수술 시간 단축(5.78 vs 12.8분, p<0.01), 7일째 통증 조절 우수; 피에조톰 즉시 변연골 소실 유의하게 작음(0.083 vs 0.54 mm, p=0.007); 6개월 골소실은 두 군 차이 없음. 일상 효율성은 치주인대 분리기 (Periotome) 우위, 신경혈관 인접부는 피에조톰; 장기 치조제 결과 동등 — 단근치 한

- `ghaeminia-2020-surgical-removal-retention-asymptomatic-impacted-wisdom` [oral-surgery/third-molar] (HIGH-no-target, 'refut' · 반증)
  - **근거 문장**: This Cochrane Intervention Review (4th update, originally published 2005) evaluates whether asymptomatic, disease-free impacted wisdom teeth (third molars) should be surgically removed or retained. The review identified only two eligible studies: one parallel-group RCT conducted in a UK dental hospital (77 adolescents who had completed orthodontic treatment with "crowded" wisdom teeth, 5-year foll
  - ▸ 출발(`ghaeminia-2020-surgical-removal-retention-asymptomatic-impacted-wisdom`) 세줄: 코크란 체계적 문헌고찰(2020 업데이트), 무증상·질병 없는 매복 사랑니 발치 vs 보존 비교 — 포함 연구 2편만(1 RCT 77명 청소년, 1 전향 코호트 416명 남성 3–25년 추적). 뼈성 매복 치아 보존 시 인접 제2대구치 치주염 위험 증가 '매우 낮은 질' 근거(RR 0.32, 95% CI 0.19–0.54 골소실; 연조직 매복 RR 0.11), 우식 위험은 차이 없음. RCT에서 치아궁 중첩(Little's index) 임상적 유의 차이 없음(발치군 0.30mm 낮음). **발치 

- `padmanabhan-2020-neurosensory-disturbance-mandibular-implant-ma` [oral-surgery/nerve-injury] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: The authors' conclusion that anterior implants carry greater risk is not supported (the CI includes zero, only 2 studies, I² = 70.9%, and the abstract's "P = 0.05" contradicts the Discussion's "P > 0.05"); "per 100 person-years" is an unusual metric for a one-time surgical complication, so use the paper for the order of magnitude and the recovery pattern, not for anterior-site claims.
  - ▸ 출발(`padmanabhan-2020-neurosensory-disturbance-mandibular-implant-ma`) 세줄: 체계적 문헌고찰 + 메타분석 (PRISMA; 전향적 연구 9편 — 비무작위 7편·무작위 임상시험 2편; 하악 임플란트 환자 n = 2,112명, 1990–2019) — 신경감각장애 (Neurosensory Disturbance, NSD) 발생률, 전방 vs 후방 위험, 회복률 평가. 2,112명 중 105명(조율 4.9%)에서 NSD 발생; Poisson 통합 발생률 13.50/100 인년 (95% CI 10.98–16.03, I² = 99.8%), 회복률 51.30/100 인년 (31.2–71.

- `erridge-2008-green-dentistry` [practice-management] (HIGH-no-target, '반박' · 반박)
  - **근거 문장**: BDJ 독자편지 (2008, Erridge): 언론의 치과 수은 비판에 반박하며 "치과에 대한 환경 감사가 이루어진 적이 있나?"라고 질문 — 치과 수은은 화산 배출 대비 오염 기여가 작고 아말감 사용은 20년간 감소 추세라고 주장.
  - ▸ 출발(`erridge-2008-green-dentistry`) 세줄: BDJ 독자편지 (2008, Erridge): 언론의 치과 수은 비판에 반박하며 "치과에 대한 환경 감사가 이루어진 적이 있나?"라고 질문 — 치과 수은은 화산 배출 대비 오염 기여가 작고 아말감 사용은 20년간 감소 추세라고 주장. 제조→진료실 폐기물·추출 공기까지 폭넓은 환경 감사, 환경 고려 치료 계획·교육 반영, '그린'의 비용효과성, BDJ의 재생지/온라인 전환을 제안 — 치과 경영·공중보건 차원의 지속가능성 의제를 2008년 시점에 문서화. 편집자 답변: BDJ는 국제 인증 지속가능 산

- `herbert-2016-aggregatibacter-actinomycetemcomitans-immunoregulator-periodontal` [oral-microbiology] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: > - 지식 공백: 비조혈계 세포(특히 조골세포) 대상 기전 연구 부족, 혈청형·균주별 이질성으로 인한 상충 결과 다수
  - ▸ 출발(`herbert-2016-aggregatibacter-actinomycetemcomitans-immunoregulator-periodontal`) 세줄: 응집간균 (Aggregatibacter actinomycetemcomitans, Aa)은 백혈구독소 (LtxA), 세포독성팽창독소 (CDT), LPS를 이용해 비조혈계(치은 상피·섬유아세포)와 조혈계(골수계·림프계) 세포 구획 전반에서 숙주 면역을 회피하고 치주 미세환경의 병적 염증을 유발한다. Aa는 여러 세포 유형에서 MAPK/NF-κB, NLRP3 인플라마좀, RANKL/OPG 신호 축을 활성화해 TNF-α·IL-1β·IL-6·IL-17 등 전염증성 사이토카인을 급증시키고, 파골세포 (Ost

- `oulghazi-2024-factors-influencing-vertical-radicular-fractures` [post-and-core] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: Scoping review; PubMed/Medline and Scopus (June 2013–June 2023) plus hand-searching; English/French; four-step selection (title, abstract, full text, analysis); data extracted on author, date, design, n, objective, intervention. No formal risk-of-bias appraisal. Selection criteria are internally contradictory (grey literature and non-English/French listed under inclusion).
  - ▸ 출발(`oulghazi-2024-factors-influencing-vertical-radicular-fractures`) 세줄: 범위 문헌고찰 (PubMed/Medline + Scopus 2013–2023, 영어·프랑스어; 1,464편 검토 후 18편 포함: 유한요소분석 8·실험실 4·시험관 3·후향 2·RCT 1): 금속 포스트-코어 수복치의 보철 하방 수직 치근파절 (Vertical Root Fracture, VRF) 관련 인자를 정리. 주요 결과: 상악 소구치·하악 대구치가 호발; 2 mm 페룰 (ferrule)이 파절저항을 유의하게 증가 (유한요소분석); 고탄성계수 합금은 응력을 거의 전부 상아질로 전달; 한 실험에

- `abreu-2024-pulp-canal-obliteration-after-trauma-sr-ma` [dental-trauma] (SOFT→endodontic-access-cavity-decision-tree, 'whereas' · 반면(대조))
  - **근거 문장**: PCO is a common pulpal response after displacement and root fracture injuries, so a trauma history should be expected to raise the pretest probability of a narrowed or invisible canal at later access, and loss of sensibility in such a tooth is not by itself proof of necrosis (the paper notes PCO leads to loss of sensibility). Because the pooled figures are prevalences from mostly cross-sectional d
  - ▸ 출발(`abreu-2024-pulp-canal-obliteration-after-trauma-sr-ma`) 세줄: 관찰연구 34편(횡단 32, 코호트 2; PROSPERO CRD42020179438; 2023년 4월 16일까지 검색; Newcastle-Ottawa 평가)을 대상으로 외상성 치아 손상 (Traumatic Dental Injury, TDI) 후 근관 폐쇄 (Pulp Canal Obliteration, PCO) 유병률을 유치·영구치에서 메타분석한 체계적 문헌고찰. random-effects 통합 PCO 유병률은 영구치 27.6% (95% CI 18.7-37.7), 유치 21.9% (95% CI 16
  - ▸ 대상(`endodontic-access-cavity-decision-tree`) 세줄: 근관 접근와동(Access Cavity) 3전략 결정 트리: 전통 접근와동(Traditional Endodontic Cavity, TEC)은 정상 해부학에서 확립된 표준(직선 진입, 잔류 debris 최소); 최소침습 접근(Minimally Invasive Access, MIA — 닌자/트러스 와동)은 임상 무작위대조시험(Randomized Controlled Trial, RCT) 없음·잔류 debris↑·근관구 탐지↓·천공↑(Kapetanaki 2021·Dioguardi 2024) — 숙련 술자

- `abreu-2024-pulp-canal-obliteration-after-trauma-sr-ma` [dental-trauma] (AMBIG→giri-2025-calcified-canal-management-sr, 'whereas' · 반면(대조))
  - **근거 문장**: PCO is a common pulpal response after displacement and root fracture injuries, so a trauma history should be expected to raise the pretest probability of a narrowed or invisible canal at later access, and loss of sensibility in such a tooth is not by itself proof of necrosis (the paper notes PCO leads to loss of sensibility). Because the pooled figures are prevalences from mostly cross-sectional d
  - ▸ 출발(`abreu-2024-pulp-canal-obliteration-after-trauma-sr-ma`) 세줄: 관찰연구 34편(횡단 32, 코호트 2; PROSPERO CRD42020179438; 2023년 4월 16일까지 검색; Newcastle-Ottawa 평가)을 대상으로 외상성 치아 손상 (Traumatic Dental Injury, TDI) 후 근관 폐쇄 (Pulp Canal Obliteration, PCO) 유병률을 유치·영구치에서 메타분석한 체계적 문헌고찰. random-effects 통합 PCO 유병률은 영구치 27.6% (95% CI 18.7-37.7), 유치 21.9% (95% CI 16

- `revilla-leon-2025-ios-accuracy-inlay-onlay-veneer-sr-ma` [inlay] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: SR+MA (34편): 인레이 준비 IOS 진도성은 프라임스캔(12.29 µm) 최우수. 전체 인레이 진도성 27.47 µm < 온레이 64.15 µm — 저자 결론은 스캐너와 수복물 유형 모두 정확도에 영향(우열은 제시 안 함). 디지털·전통 인상 간 변연 불일치 유의차 없음; 내부 불일치는 전통 인상 쪽이 더 높았으나 유의성 서술이 초록 안에서 상충(결과: 하위군 차이 p<0.001, 결론: 유의하지 않음).
  - ▸ 출발(`revilla-leon-2025-ios-accuracy-inlay-onlay-veneer-sr-ma`) 세줄: SR+MA (34편): 인레이 준비 IOS 진도성은 프라임스캔(12.29 µm) 최우수. 전체 인레이 진도성 27.47 µm < 온레이 64.15 µm — 저자 결론은 스캐너와 수복물 유형 모두 정확도에 영향(우열은 제시 안 함). 디지털·전통 인상 간 변연 불일치 유의차 없음; 내부 불일치는 전통 인상 쪽이 더 높았으나 유의성 서술이 초록 안에서 상충(결과: 하위군 차이 p<0.001, 결론: 유의하지 않음).

- `ozaki-2021-cbct-effective-dose-monte-carlo-simulation` [radiology] (HIGH-no-target, 'contrary to' · 상반된 결과)
  - **근거 문장**: Tiling small fields was not dose-sparing in the results, although the abstract's conclusion recommends multiple small-FOV scans for radiation protection, contrary to its own 1.2-fold finding.
  - ▸ 출발(`ozaki-2021-cbct-effective-dose-monte-carlo-simulation`) 세줄: 가상 Rando 팬텀과 PHITS 코드를 이용한 step-and-shoot 몬테카를로 방법으로 3DX Accuitomo FPD8의 대형·소형 FOV CBCT 유효선량을 추정하고 TLD 측정값으로 검증한 체외 연구. 대형 FOV 5°·소형 FOV 10° 각도 간격이 1° 간격 수준의 정확도를 재현하면서 계산 비용 절감; 소형 FOV 6회 촬영 ≈ 대형 FOV 1회의 약 1.2배 유효선량. 결과상 소형 FOV 반복은 선량 절감이 아니었으나, 초록 결론은 방사선 방호 관점에서 소형 FOV 여러 번을 권

- `ozaki-2021-cbct-effective-dose-monte-carlo-simulation` [radiology] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: 결과상 소형 FOV 반복은 선량 절감이 아니었으나, 초록 결론은 방사선 방호 관점에서 소형 FOV 여러 번을 권장해 자체 결과(1.2배)와 상충함.
  - ▸ 출발(`ozaki-2021-cbct-effective-dose-monte-carlo-simulation`) 세줄: 가상 Rando 팬텀과 PHITS 코드를 이용한 step-and-shoot 몬테카를로 방법으로 3DX Accuitomo FPD8의 대형·소형 FOV CBCT 유효선량을 추정하고 TLD 측정값으로 검증한 체외 연구. 대형 FOV 5°·소형 FOV 10° 각도 간격이 1° 간격 수준의 정확도를 재현하면서 계산 비용 절감; 소형 FOV 6회 촬영 ≈ 대형 FOV 1회의 약 1.2배 유효선량. 결과상 소형 FOV 반복은 선량 절감이 아니었으나, 초록 결론은 방사선 방호 관점에서 소형 FOV 여러 번을 권

- `gamba-2024-dental-imaging-pregnancy-fetal-dose-sr` [radiology] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: Dental imaging in pregnancy should not be restricted when clinically indicated and no evidence supports lead aprons or thyroid shields; the low-birth-weight signal (Hujoel) carried high risk of bias and was contradicted by later data.
  - ▸ 출발(`gamba-2024-dental-imaging-pregnancy-fetal-dose-sr`) 세줄: 체계적 문헌고찰(PubMed·Scopus·WoS 2023-05, RoBANS) — 임신부 후향 연구 3편 + 여성 팬텀 선량 연구 4편, 총 7편으로 구내·파노라마·CBCT의 태아 안전성 평가. 디지털 구내촬영 1회 태아 선량 약 6–7 µGy — 배아 사망 역치(~100 mGy)의 약 1/14,000, 지적장애·소두증 역치(300 mGy)의 약 1/42,000. 10 mGy 미만에서 소아암 위험은 확인되지 않음. 임상적 적응증이 있으면 임신부 치과촬영을 제한하지 말아야 하며, 납 앞치마·갑상선 

- `gamba-2024-dental-imaging-pregnancy-fetal-dose-sr` [radiology] (HIGH-no-target, '반박' · 반박)
  - **근거 문장**: 임상적 적응증이 있으면 임신부 치과촬영을 제한하지 말아야 하며, 납 앞치마·갑상선 차폐가 필요하다는 근거는 없다. 저체중아 연관(Hujoel)은 비뚤림 위험이 높고 이후 자료로 반박됨.
  - ▸ 출발(`gamba-2024-dental-imaging-pregnancy-fetal-dose-sr`) 세줄: 체계적 문헌고찰(PubMed·Scopus·WoS 2023-05, RoBANS) — 임신부 후향 연구 3편 + 여성 팬텀 선량 연구 4편, 총 7편으로 구내·파노라마·CBCT의 태아 안전성 평가. 디지털 구내촬영 1회 태아 선량 약 6–7 µGy — 배아 사망 역치(~100 mGy)의 약 1/14,000, 지적장애·소두증 역치(300 mGy)의 약 1/42,000. 10 mGy 미만에서 소아암 위험은 확인되지 않음. 임상적 적응증이 있으면 임신부 치과촬영을 제한하지 말아야 하며, 납 앞치마·갑상선 

- `al-sulimman-2025-composite-amalgam-failure-risk-sr-ma` [dental-materials] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: 연구 간 실패 정의 이질성이 핵심 제한점 — Tobias 2024(빅데이터, 레진 실패 11.87% vs 아말감 17.38%로 레진 유리)와 결과 상충; 표준화된 실패 기준과 교란 통제가 요구됨.
  - ▸ 출발(`al-sulimman-2025-composite-amalgam-failure-risk-sr-ma`) 세줄: SR+MA(PRISMA; PubMed·Cochrane·Google Scholar; 13편; 추적 ≥12개월; 1990~): 영구 구치부 복합레진(Composite Resin) vs 아말감(Amalgam) 수복물 실패 위험 비교. 무작위 효과 메타분석: RR 0.96(95% CI 0.68–1.34) — 통계적 유의차 없음; 아말감 실패비율 0–50%, 레진 0–62.7%; 출판 비뚤림 없음(Egger's p>0.05). 연구 간 실패 정의 이질성이 핵심 제한점 — Tobias 2024(빅데이터, 레

- `baroudi-2025-clinical-adjustment-of-zirconia-reinforced` [dental-materials/ceramic] (SOFT→mohammadi-bassir-2017-grinding-overglazing-polishing-zirconia, 'whereas' · 반면(대조))
  - **근거 문장**: - [[dental-materials/zirconia/mohammadi-bassir-2017-grinding-overglazing-polishing-zirconia]] — the mirror-image material: in Y-TZP, polishing after grinding partially restores roughness and strength, whereas here polishing could not; read together they show the repair lever is material-specific.
  - ▸ 출발(`baroudi-2025-clinical-adjustment-of-zirconia-reinforced`) 세줄: 시험관 연구(Materials 2025, 4군 × n = 15, 직경 15 mm × 두께 1.2 mm 디스크): 지르코니아 강화 리튬실리케이트 (Zirconia-reinforced Lithium Silicate, ZLS — Suprinity)와 리튬디실리케이트 (Lithium Disilicate, LDS — IPS e.max CAD)를 초미세 원통형 다이아몬드 버(3099 FF)로 결정화 전(AC) 또는 결정화 후 연마까지 시행(CA)해 이축 굴곡강도 (Biaxial Flexural Strengt
  - ▸ 대상(`mohammadi-bassir-2017-grinding-overglazing-polishing-zirconia`) 세줄: in-vitro(J Prosthet Dent 2017, 이란, 5군): Y-TZP × 기준연마·연삭 단독·연삭+오버유약·연삭+2단계연마·연삭+연마키트 — 표면조도(Ra, Rz)·굴곡강도·XRD+SEM 분석. 군간 Ra·Rz·굴곡강도 유의차(p<0.001); 연삭 후 연마: 표면 특성·기계적 물성 부분 회복; 오버유약 단독: 연삭 손상 보상에 불충분. 임상적으로 조립 연삭 후 오버유약만으로는 불충분 — 연마가 권장 교정 처치; 연삭+연마 조합이 임상 프로토콜의 기준.

- `baroudi-2025-clinical-adjustment-of-zirconia-reinforced` [dental-materials/ceramic] (SOFT→mohammadi-bassir-2017-grinding-overglazing-polishing-zirconia, 'Unlike' · 다름)
  - **근거 문장**: Serves the **timing** axis of the 2026-11-12 `zirconia-occlusal-adjustment` surveillance topic ("how much adjustment is tolerable — and when"): it is the first held study to put the *same* diamond-bur adjustment before vs after crystallization in two glass-ceramics, showing that the moment of adjustment, not the material, controls the strength loss. Unlike the zirconia grinding literature (where p
  - ▸ 출발(`baroudi-2025-clinical-adjustment-of-zirconia-reinforced`) 세줄: 시험관 연구(Materials 2025, 4군 × n = 15, 직경 15 mm × 두께 1.2 mm 디스크): 지르코니아 강화 리튬실리케이트 (Zirconia-reinforced Lithium Silicate, ZLS — Suprinity)와 리튬디실리케이트 (Lithium Disilicate, LDS — IPS e.max CAD)를 초미세 원통형 다이아몬드 버(3099 FF)로 결정화 전(AC) 또는 결정화 후 연마까지 시행(CA)해 이축 굴곡강도 (Biaxial Flexural Strengt
  - ▸ 대상(`mohammadi-bassir-2017-grinding-overglazing-polishing-zirconia`) 세줄: in-vitro(J Prosthet Dent 2017, 이란, 5군): Y-TZP × 기준연마·연삭 단독·연삭+오버유약·연삭+2단계연마·연삭+연마키트 — 표면조도(Ra, Rz)·굴곡강도·XRD+SEM 분석. 군간 Ra·Rz·굴곡강도 유의차(p<0.001); 연삭 후 연마: 표면 특성·기계적 물성 부분 회복; 오버유약 단독: 연삭 손상 보상에 불충분. 임상적으로 조립 연삭 후 오버유약만으로는 불충분 — 연마가 권장 교정 처치; 연삭+연마 조합이 임상 프로토콜의 기준.

- `baroudi-2025-clinical-adjustment-of-zirconia-reinforced` [dental-materials/ceramic] (AMBIG→moeeduddin-2020-firing-etching-zls-theracem-bond, 'Unlike' · 다름)
  - **근거 문장**: Serves the **timing** axis of the 2026-11-12 `zirconia-occlusal-adjustment` surveillance topic ("how much adjustment is tolerable — and when"): it is the first held study to put the *same* diamond-bur adjustment before vs after crystallization in two glass-ceramics, showing that the moment of adjustment, not the material, controls the strength loss. Unlike the zirconia grinding literature (where p
  - ▸ 출발(`baroudi-2025-clinical-adjustment-of-zirconia-reinforced`) 세줄: 시험관 연구(Materials 2025, 4군 × n = 15, 직경 15 mm × 두께 1.2 mm 디스크): 지르코니아 강화 리튬실리케이트 (Zirconia-reinforced Lithium Silicate, ZLS — Suprinity)와 리튬디실리케이트 (Lithium Disilicate, LDS — IPS e.max CAD)를 초미세 원통형 다이아몬드 버(3099 FF)로 결정화 전(AC) 또는 결정화 후 연마까지 시행(CA)해 이축 굴곡강도 (Biaxial Flexural Strengt

- `aburawa-2026-effect-of-a-silicon-carbide` [dental-materials/zirconia] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: This negative finding establishes that the SiC bur cannot be recommended as a substitute or adjunct to APA for routine 4Y-PSZ zirconia cementation, contradicting any assumption that the SiC bur's utility in ceramic repair extends to primary zirconia surface treatment.
  - ▸ 출발(`aburawa-2026-effect-of-a-silicon-carbide`) 세줄: 아부라와 등(2026)은 4Y-PSZ(다층 지르코니아)에 공기분사연마(Airborne Particle Abrasion, APA), 탄화규소 버(SiC bur), APA+SiC 순서 처리 후 PANAVIA V5로 접착, 5,000회 열순환 후 전단결합강도(Shear Bond Strength, SBS)를 비교하는 파일럿 연구를 시행했다. 치마라 세라믹 수리 시스템의 SiC 버가 일반 지르코니아 접착에서 APA의 대안 또는 보조 수단이 될 수 있는지를 검증했다. APA(37.0 MPa)는 SiC 버(2

- `yan-2018-load-bearing-capacity-lithium-disilicate` [dental-materials/zirconia] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: **Cross-check (2026-11-30).** These cubic fractions (3Y 29%) contradict the "3Y <15% cubic" figure circulated with a Zhang & Lawn 2018 citation on social media — grade labels do not fix phase content across manufacturers.
  - ▸ 출발(`yan-2018-load-bearing-capacity-lithium-disilicate`) 세줄: 시험관 3층 구조 연구(NYU; Luxisse 3Y-TZP/4Y-PSZ/5Y-PSZ vs IPS e.max CAD; Ø12 × 1 mm 원판, 재료당 n=10): ISO 6872 피스톤-온-쓰리볼 이축강도 + 상아질 유사 G10 기판에 접착한 원판의 헤르츠 압입 방사균열 하중, plate-on-foundation 이론으로 검증. 단독: LiDi 488 MPa ≈ 5Y 593 MPa, 4Y는 LiDi의 약 1.5배·3Y는 약 2배; 접착·상아질 지지 시: LiDi 872 N ≈ 4Y 864 N > 

- `caglar-2018-the-effect-of-various-polishing` [dental-materials/zirconia] (HIGH-no-target, 'counterpoint' · 반대 논점)
  - **근거 문장**: - Negative phase-transformation finding for both grinding and polishing under water cooling — a counterpoint to reports of monoclinic increase with prolonged polishing.
  - ▸ 출발(`caglar-2018-the-effect-of-various-polishing`) 세줄: in vitro 연구(J Adv Prosthodont 2018; 지르코니아 디스크 100개, 군당 n=20): 다이아몬드 버로 교합 조정을 재현(20초, 수냉)하고 지르코니아 연마 킷 2종과 도재 연마 킷 1종을 표면거칠기 (surface roughness, Ra)·SEM·XRD로 비교. 연삭 후 Ra 1.77 µm → 지르코니아 킷 0.28 µm(마이싱어)·0.23 µm(EVE Diacera), 도재 킷 0.78 µm (모든 연마군이 연삭군보다 매끄러움 p<.05; 지르코니아 킷 간 차이 없음 

- `woraganjanaboon-2025-5y-tzp-vs-lds-antagonist-enamel-wear-rct` [dental-materials/zirconia] (HIGH-no-target, 'contrary to' · 상반된 결과)
  - **근거 문장**: Authors conclude polished 5Y-TZP and lithium disilicate crowns did not increase enamel wear beyond enamel-on-enamel, contrary to laboratory studies; limits are a small sample, 2-year follow-up, and an abstract-only record (no dropouts, no vertical-loss values, no wear rate in the abstract).
  - ▸ 출발(`woraganjanaboon-2025-5y-tzp-vs-lds-antagonist-enamel-wear-rct`) 세줄: 무작위 임상시험 (J Prosthet Dent 2025; 참가자 24명, 군당 n=12): 연마한 CAD-CAM 5Y-TZP 크라운 (Lava Esthetic Fluorescent)과 연마한 리튬 디실리케이트 크라운 (IPS e.max CAD)을 제1대구치에 장착하고 반대쪽 제1대구치·대합치를 자연 에나멜 대조로 사용, 6개월 간격 recall로 2년 추적; 초록만 확보한 기록. 대합 에나멜 부피 손실은 에나멜 대조와 차이가 없었고 (지르코니아군 ZTE 0.042 ±0.005 mm3 대 ZCE 0

- `woraganjanaboon-2025-5y-tzp-vs-lds-antagonist-enamel-wear-rct` [dental-materials/zirconia] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: 지르코니아 대합 에나멜 마모 overview에는 임상 RCT가 소수였고, 연마한 5Y-TZP와 리튬 디실리케이트(LDS) 크라운을 같은 설계에서 자연 에나멜 대조와 함께 2년간 추적한 데이터가 없었다. 이 RCT는 두 재료 모두 에나멜 대 에나멜 대조보다 마모가 크지 않았다고 보고해, 지르코니아가 자연 에나멜보다 마모를 더 일으켰다는 Khan 2026·Mao 2024 NMA 및 Bömicke 2025와 상충하고, LDS는 자연 에나멜과 구별되지 않는다는 Mao 2024와는 일치한다. (초록만 확보)
  - ▸ 출발(`woraganjanaboon-2025-5y-tzp-vs-lds-antagonist-enamel-wear-rct`) 세줄: 무작위 임상시험 (J Prosthet Dent 2025; 참가자 24명, 군당 n=12): 연마한 CAD-CAM 5Y-TZP 크라운 (Lava Esthetic Fluorescent)과 연마한 리튬 디실리케이트 크라운 (IPS e.max CAD)을 제1대구치에 장착하고 반대쪽 제1대구치·대합치를 자연 에나멜 대조로 사용, 6개월 간격 recall로 2년 추적; 초록만 확보한 기록. 대합 에나멜 부피 손실은 에나멜 대조와 차이가 없었고 (지르코니아군 ZTE 0.042 ±0.005 mm3 대 ZCE 0

- `khan-2026-3y-vs-5y-zirconia-antagonist-enamel-wear-pilot-rct` [dental-materials/zirconia] (HIGH-no-target, 'in contrast to' · 대조)
  - **근거 문장**: - No detectable 3Y vs 5Y difference in crown wear or opposing enamel wear, in contrast to Hussein 2026.
  - ▸ 출발(`khan-2026-3y-vs-5y-zirconia-antagonist-enamel-wear-pilot-rct`) 세줄: 파일럿 전향적 무작위 분할구강 임상시험 (J Prosthet Dent 2026; n=11, 각 참가자의 양측 하악 제1대구치에 연마한 불투명 3 mol% 이트리아 지르코니아 크라운 [Lava Plus, OZ] 1개와 반투명 5 mol% 이트리아 지르코니아 크라운 [Lava Esthetic, TZ] 1개, 동일 연마 키트, 1년 추적); 초록만 확보한 기록. 기저 시점과 1년 시점의 스캔 모형을 3차원 중첩해 마모 측정: 대합 에나멜 마모는 OZ·TZ 대구치 부위가 자연 에나멜 대 자연 에나멜 (N

- `khan-2026-3y-vs-5y-zirconia-antagonist-enamel-wear-pilot-rct` [dental-materials/zirconia] (HIGH-no-target, '대비되는' · 대비)
  - **근거 문장**: 기존 지르코니아 대합 에나멜 마모 overview는 3Y/5Y 등급별 임상 마모 차이를 거의 임상 데이터 없이 다뤘다. 이 파일럿 분할구강 RCT는 동일 연마 키트 아래 3 mol% 대 5 mol% 이트리아 지르코니아를 같은 환자 내에서 직접 비교하며, 등급 차이가 나타났던 Hussein 2026과 대비되는 결과를 제공한다. (초록만 확보)
  - ▸ 출발(`khan-2026-3y-vs-5y-zirconia-antagonist-enamel-wear-pilot-rct`) 세줄: 파일럿 전향적 무작위 분할구강 임상시험 (J Prosthet Dent 2026; n=11, 각 참가자의 양측 하악 제1대구치에 연마한 불투명 3 mol% 이트리아 지르코니아 크라운 [Lava Plus, OZ] 1개와 반투명 5 mol% 이트리아 지르코니아 크라운 [Lava Esthetic, TZ] 1개, 동일 연마 키트, 1년 추적); 초록만 확보한 기록. 기저 시점과 1년 시점의 스캔 모형을 3차원 중첩해 마모 측정: 대합 에나멜 마모는 OZ·TZ 대구치 부위가 자연 에나멜 대 자연 에나멜 (N

- `lopez-valverde-2025-bone-expansion-compaction-densification-narrow-crests-sr-ma` [bone-regeneration] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: 임상과 전임상 간 상충(전임상은 골임플란트접촉률, Bone-to-Implant Contact, BIC·골통합 개선 없음; RCT 1편이 임플란트 실패 3건을 과밀도화 탓으로 보고) — 저자 결론은 유용·신뢰 가능하다는 쪽이나 더 잘 설계된 연구가 필요하다고 함.
  - ▸ 출발(`lopez-valverde-2025-bone-expansion-compaction-densification-narrow-crests-sr-ma`) 세줄: PROSPERO 등록 SR+MA(10편, n=241, RCT 5+관찰 5): 수평위축 ≤2.5 mm 성인에서 골확장(Ridge Expansion)·압축(Compaction)·골밀도화(Osteodensification, ODT)의 골밀도(Bone Density, BD)·치조정확장(Crestal Expansion, CE)·임플란트안정성지수(Implant Stability Quotient, ISQ) 통합. BD SMD −0.71(p=0.002, I²=0%이나 2편뿐이고 1편은 전후 비교)·CE SMD 

- `lopez-valverde-2025-bone-expansion-compaction-densification-narrow-crests-sr-ma` [bone-regeneration] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: - Foregrounds the **clinical-vs-preclinical contradiction**: clinical pooling favors densification, but sheep/porcine/murine models show no BIC or osseointegration gain, and one RCT (Rizk 2024) attributed 3 implant failures to over-densifying the narrow crest (reduced blood supply, heat) and recommends expansion only when GBR, bone blocks, or crestal split are not feasible. That ranking is Rizk 20
  - ▸ 출발(`lopez-valverde-2025-bone-expansion-compaction-densification-narrow-crests-sr-ma`) 세줄: PROSPERO 등록 SR+MA(10편, n=241, RCT 5+관찰 5): 수평위축 ≤2.5 mm 성인에서 골확장(Ridge Expansion)·압축(Compaction)·골밀도화(Osteodensification, ODT)의 골밀도(Bone Density, BD)·치조정확장(Crestal Expansion, CE)·임플란트안정성지수(Implant Stability Quotient, ISQ) 통합. BD SMD −0.71(p=0.002, I²=0%이나 2편뿐이고 1편은 전후 비교)·CE SMD 

- `huang-2024-biomaterial-scaffolds-maxillofacial-bone-te` [bone-regeneration] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: 치조골 증대 연구는 대부분 심한 합병증 없이 골을 얻었으나 말 유래 이종골 블록(Bio-Graft)은 평균 28.9개월에 5명 중 4명에서 이식 실패; Ossix Volumax 임상시험 1편(30명, 9개월)에서는 동결건조 동종골 (Freeze-Dried Bone Allograft, FDBA)군 부피가 266 ± 149→360 ± 138 mm³로 늘었지만 **Volumax군 변화는 미미**했음; 자가 혈소판 농축물은 치주 결손에서 유익했고 치근단·발치와에서는 효과가 의문이거나 상충.
  - ▸ 출발(`huang-2024-biomaterial-scaffolds-maxillofacial-bone-te`) 세줄: 악안면 골 조직공학 (Bone Tissue Engineering, BTE)용 생체재료 지지체에 대한 서술적 리뷰(Bioactive Materials 2024, 중산대·브리티시컬럼비아대) — 설계 조건, 임상연구(표 1–5: 치조골 증대·악골·치근단·발치와/치조제 보존·치주 결손), 전임상 신기술(표 6–8)을 정리; 검색 전략과 비뚤림 위험 평가는 보고되지 않음. 치조골 증대 연구는 대부분 심한 합병증 없이 골을 얻었으나 말 유래 이종골 블록(Bio-Graft)은 평균 28.9개월에 5명 중 4명

- `huang-2024-biomaterial-scaffolds-maxillofacial-bone-te` [bone-regeneration] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: The review sets out what a scaffold for the jaws must do (fit an irregular shape, carry load, vascularize, resist oral bacteria, degrade in step with bone), then tabulates recent clinical studies and preclinical innovations. Its clinical reading is cautious: most materials were safe within follow-up, but efficacy results are "often contradictory". The preclinical part covers drug, cell and extrace
  - ▸ 출발(`huang-2024-biomaterial-scaffolds-maxillofacial-bone-te`) 세줄: 악안면 골 조직공학 (Bone Tissue Engineering, BTE)용 생체재료 지지체에 대한 서술적 리뷰(Bioactive Materials 2024, 중산대·브리티시컬럼비아대) — 설계 조건, 임상연구(표 1–5: 치조골 증대·악골·치근단·발치와/치조제 보존·치주 결손), 전임상 신기술(표 6–8)을 정리; 검색 전략과 비뚤림 위험 평가는 보고되지 않음. 치조골 증대 연구는 대부분 심한 합병증 없이 골을 얻었으나 말 유래 이종골 블록(Bio-Graft)은 평균 28.9개월에 5명 중 4명

- `brunello-2026-global-consensus-maintenance` [bone-regeneration] (SOFT→supportive-peri-implant-therapy-maintenance-overview, 'disagree' · 불일치)
  - **근거 문장**: 1st Global Consensus for Clinical Guidelines (GCCG) 2025 — single-round survey of 116 experts from 43 countries on edentulous maxilla rehabilitation with sinus lift/bone augmentation. Contains dedicated maintenance section with consensus on annual full-mouth pocket charts (85.4%) and intraoral radiographs (78.5%), against routine CBCT (77.7% disagreement). No consensus on panoramic radiographs. Di
  - ▸ 출발(`brunello-2026-global-consensus-maintenance`) 세줄: 2025년 제1차 글로벌 임상 가이드라인 합의(GCCG) 사전 설문조사: 43개국 217명 전문가 대상, 116명 완료(응답률 53.5%). 무치악 상악 재건(상악동거상/골증대 포함) 94개 진술 중 44개(46.8%) 합의, 4개(4.3%) 강력 합의 도출. 유지관리 섹션: 연 1회 전악 포켓 차트(85.4%)와 치근단 방사선(78.5%) 합의, 루틴 CBCT는 반대(77.7%), 파노라마 방사선은 합의 불성립. 향후 연구 필수 아웃컴으로 수술/보철/생물학적 합병증과 변연골소실 강력 합의.
  - ▸ 대상(`supportive-peri-implant-therapy-maintenance-overview`) 세줄: 4편 종합(SR 2편, 내러티브/임상 2편) — Mojaver 2025(25편 SR: RCT 9+코호트 13+증례대조 3), Lanzetti 2024(full-arch 11편), Ramseier 2024(883명/11,842회 SPT 방문), Barclay 2026(임상 framing). 위험도 기반 지지 임플란트주위 치료(Supportive Peri-Implant Therapy, SPiT)는 고정주기·무관리 대비 우월: 탐침깊이(PD) −1.0–1.5 mm, 탐침시출혈(BoP) −10–25%p,

- `brunello-2026-global-consensus-maintenance` [bone-regeneration] (AMBIG→gbr-barrier-membrane-overview, 'disagree' · 불일치)
  - **근거 문장**: 1st Global Consensus for Clinical Guidelines (GCCG) 2025 — single-round survey of 116 experts from 43 countries on edentulous maxilla rehabilitation with sinus lift/bone augmentation. Contains dedicated maintenance section with consensus on annual full-mouth pocket charts (85.4%) and intraoral radiographs (78.5%), against routine CBCT (77.7% disagreement). No consensus on panoramic radiographs. Di
  - ▸ 출발(`brunello-2026-global-consensus-maintenance`) 세줄: 2025년 제1차 글로벌 임상 가이드라인 합의(GCCG) 사전 설문조사: 43개국 217명 전문가 대상, 116명 완료(응답률 53.5%). 무치악 상악 재건(상악동거상/골증대 포함) 94개 진술 중 44개(46.8%) 합의, 4개(4.3%) 강력 합의 도출. 유지관리 섹션: 연 1회 전악 포켓 차트(85.4%)와 치근단 방사선(78.5%) 합의, 루틴 CBCT는 반대(77.7%), 파노라마 방사선은 합의 불성립. 향후 연구 필수 아웃컴으로 수술/보철/생물학적 합병증과 변연골소실 강력 합의.

- `arroteia-2025-alveolar-ridge-preservation-posterior-rct` [bone-regeneration/ridge-preservation] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: Grafted groups gained more vertical bone and kept their crestal width (−1.0 and +0.9 mm, not significant), while non-grafted groups lost width significantly (USH −3.4 mm, MFGG −2.9 mm); the abstract says horizontal loss was significant in all groups, which contradicts the paper's own Table 2.
  - ▸ 출발(`arroteia-2025-alveolar-ridge-preservation-posterior-rct`) 세줄: 후방 발치와 4군 무작위 대조 시험 (Randomized Controlled Trial, RCT; 군당 22명 배정, 분석 17·19·17·18): 자연치유 (USH), 변형 유리치은이식 (MFGG) 단독, MFGG+이종골, 티타늄 막+이종골 (TM+XG)을 6개월 CBCT로 비교. 이식군은 수직 골이 더 늘고 치조정 폭도 유지됐으나(−1.0, +0.9 mm, 비유의) 무이식군은 폭이 유의하게 줄었다(USH −3.4, MFGG −2.9 mm). 초록의 "모든 군에서 수평 감소 유의"는 본문·표 2

- `benekou-2025-histological-arp-vs-spontaneous-healing-sr-ma` [bone-regeneration/ridge-preservation] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: SR+MA of 22 RCTs (n=816) finds no significant overall benefit of ARP on histological new bone formation vs spontaneous healing (MD −5.86%, p=0.15), but PRF/PRP confers +16.28% (p<0.0001), xenograft+membrane yields −22.47% (p=0.003–0.04, reported inconsistently), and the long-term sensitivity result is internally contradictory (negative MD described as favoring ARP).
  - ▸ 출발(`benekou-2025-histological-arp-vs-spontaneous-healing-sr-ma`) 세줄: 체계적 고찰 및 메타분석 (Systematic Review + Meta-Analysis, SR+MA) — 22개 무작위대조시험 (Randomized Controlled Trial, RCT) (816명; 치조제 보존술 (Alveolar Ridge Preservation, ARP) 505 / 자연치유 311) — 발치 후 생검으로 확인한 조직형태학적 결과(신생골 형성률·결합조직률·잔존이식재율) 비교; PRISMA 2020, 변량효과 모형, GRADE 중간 확실도. 전체 분석에서 ARP vs 자연치유 

- `benekou-2025-histological-arp-vs-spontaneous-healing-sr-ma` [bone-regeneration/ridge-preservation] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: - The >3-month sensitivity result is internally contradictory and should not be used to argue for or against delayed implant placement
  - ▸ 출발(`benekou-2025-histological-arp-vs-spontaneous-healing-sr-ma`) 세줄: 체계적 고찰 및 메타분석 (Systematic Review + Meta-Analysis, SR+MA) — 22개 무작위대조시험 (Randomized Controlled Trial, RCT) (816명; 치조제 보존술 (Alveolar Ridge Preservation, ARP) 505 / 자연치유 311) — 발치 후 생검으로 확인한 조직형태학적 결과(신생골 형성률·결합조직률·잔존이식재율) 비교; PRISMA 2020, 변량효과 모형, GRADE 중간 확실도. 전체 분석에서 ARP vs 자연치유 

- `ne-2022-treatment-dental-erosion-systematic-review` [dental-erosion] (HIGH-no-target, '뒤집' · 뒤집음)
  - **근거 문장**: 포함 연구가 4편이고 방법이 이질적이며 물만 쓴 음성대조군과 획득피막 (acquired pellicle)이 없어 CPP-ACP 신호는 가설 수준이고, '불소는 효과 없음'으로 일반화하면 안 된다. 스태너스불화물 치약을 우위로 본 상위 수준 우산 리뷰 (umbrella review)를 뒤집지 못한다.
  - ▸ 출발(`ne-2022-treatment-dental-erosion-systematic-review`) 세줄: 체계적 문헌고찰 (Systematic Review, SR; 메타분석 없음): 인간 영구치에 국소 항침식제를 적용하고 인공타액 (artificial saliva) 대조군과 비교한 실험실 연구 (in vitro) 4편만 포함 (표본 n = 35, 150, 40, 36; 522편 검색), 비뚤림 위험 (risk of bias) 3편 낮음·1편 높음. 불소 치약 2편은 인공타액 대비 뚜렷한 항침식 효과가 없었고 (브라질 연구에서 Sensodyne Pronamel과 Elmex Erosion Protecti

- `salari-2026-global-prevalence-tooth-wear-general-population` [dental-erosion] (HIGH-no-target, 'conflicting result' · 상충 결과)
  - **근거 문장**: Individual study prevalences span roughly 1.4% to 97.9%. The abstract's "92,153 individuals with TW" is ambiguous (total vs affected). The factor table (GERD, acidic drinks, sex) lists p-values from a few single studies with conflicting results and is not a pooled association.
  - ▸ 출발(`salari-2026-global-prevalence-tooth-wear-general-population`) 세줄: 일반 인구의 치아 마모 (Tooth Wear) 유병률에 대한 체계적 문헌고찰 (Systematic Review)과 메타분석 (Meta-analysis): 2024년 11월까지 검색, STROBE 선별 후 단면연구 133편; 치아 마모는 교모 (Attrition)·침식 (Erosion)·마모 (Abrasion)·치경부 쐐기결손 기전 (Abfraction)을 모두 포함하며 포함 연구 다수는 침식을 측정. 전 세계 통합 유병률은 40.8% (95% CI 36.7-45.0), I2 99.1%; Egger

- `chatzidimitriou-2024-role-calcium-prevention-erosive-tooth` [dental-erosion] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: Calcium added to juice drinks reduced enamel loss (blackcurrant vs orange juice: 2.6 times less enamel loss, p = 0.0001, I2 = 89%); chewing gum with vs without CPP-ACP showed no significant difference in surface microhardness (p = 0.31, I2 = 71%); results for milk and CPP-ACP pastes were contradictory.
  - ▸ 출발(`chatzidimitriou-2024-role-calcium-prevention-erosive-tooth`) 세줄: 치아 침식마모 (Erosive Tooth Wear, ETW) 예방에 대한 칼슘 제제를 평가한 in situ 무작위대조시험 체계적 고찰 및 메타분석 (PROSPERO CRD42021229819)으로, 869편 중 21편이 선정되었다. 주스에 칼슘을 첨가하면 법랑질 손실이 감소했고(블랙커런트 주스가 오렌지 주스 대비 2.6배 적은 손실, p = 0.0001, I2 = 89%), 카제인 포스포펩타이드-비정질 인산칼슘 (Casein Phosphopeptide-Amorphous Calcium Phospha

- `chatzidimitriou-2024-role-calcium-prevention-erosive-tooth` [dental-erosion] (HIGH-no-target, '상반되' · 상반)
  - **근거 문장**: 주스에 칼슘을 첨가하면 법랑질 손실이 감소했고(블랙커런트 주스가 오렌지 주스 대비 2.6배 적은 손실, p = 0.0001, I2 = 89%), 카제인 포스포펩타이드-비정질 인산칼슘 (Casein Phosphopeptide-Amorphous Calcium Phosphate, CPP-ACP) 함유 껌은 유무 간 표면 미세경도 차이가 없었으며(p = 0.31, I2 = 71%), 우유와 CPP-ACP 페이스트의 결과는 상반되었다.
  - ▸ 출발(`chatzidimitriou-2024-role-calcium-prevention-erosive-tooth`) 세줄: 치아 침식마모 (Erosive Tooth Wear, ETW) 예방에 대한 칼슘 제제를 평가한 in situ 무작위대조시험 체계적 고찰 및 메타분석 (PROSPERO CRD42021229819)으로, 869편 중 21편이 선정되었다. 주스에 칼슘을 첨가하면 법랑질 손실이 감소했고(블랙커런트 주스가 오렌지 주스 대비 2.6배 적은 손실, p = 0.0001, I2 = 89%), 카제인 포스포펩타이드-비정질 인산칼슘 (Casein Phosphopeptide-Amorphous Calcium Phospha

- `chatzidimitriou-2024-role-calcium-prevention-erosive-tooth` [dental-erosion] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: Of 869 retrieved studies, 21 were eligible. Calcium-fortified acidic drinks showed the clearest benefit, whereas CPP-ACP chewing gum did not differ from control gum on microhardness and milk and CPP-ACP pastes gave contradictory results. Clinical weight is therefore limited: the signal supports calcium as a dietary-acid modifier, not a proven restorative or clinical ETW-arresting treatment.
  - ▸ 출발(`chatzidimitriou-2024-role-calcium-prevention-erosive-tooth`) 세줄: 치아 침식마모 (Erosive Tooth Wear, ETW) 예방에 대한 칼슘 제제를 평가한 in situ 무작위대조시험 체계적 고찰 및 메타분석 (PROSPERO CRD42021229819)으로, 869편 중 21편이 선정되었다. 주스에 칼슘을 첨가하면 법랑질 손실이 감소했고(블랙커런트 주스가 오렌지 주스 대비 2.6배 적은 손실, p = 0.0001, I2 = 89%), 카제인 포스포펩타이드-비정질 인산칼슘 (Casein Phosphopeptide-Amorphous Calcium Phospha

- `chatzidimitriou-2024-role-calcium-prevention-erosive-tooth` [dental-erosion] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: - Milk and CPP-ACP pastes: contradictory.
  - ▸ 출발(`chatzidimitriou-2024-role-calcium-prevention-erosive-tooth`) 세줄: 치아 침식마모 (Erosive Tooth Wear, ETW) 예방에 대한 칼슘 제제를 평가한 in situ 무작위대조시험 체계적 고찰 및 메타분석 (PROSPERO CRD42021229819)으로, 869편 중 21편이 선정되었다. 주스에 칼슘을 첨가하면 법랑질 손실이 감소했고(블랙커런트 주스가 오렌지 주스 대비 2.6배 적은 손실, p = 0.0001, I2 = 89%), 카제인 포스포펩타이드-비정질 인산칼슘 (Casein Phosphopeptide-Amorphous Calcium Phospha

- `greenstein-2018-need-replace-missing-second-molar` [occlusion] (HIGH-no-target, 'refut' · 반증)
  - **근거 문장**: - Synthesizes the paradox that super-eruption is common but occlusal interference is not a predictable downstream consequence, refuting reflexive replacement.
  - ▸ 출발(`greenstein-2018-need-replace-missing-second-molar`) 세줄: 제2대구치 (Second Molar) 결손 후 임플란트 (Implant) 수복 여부를 평가한 서술적 문헌고찰 — 저작효율 (Masticatory Efficiency)·과맹출·교합간섭 (Occlusal Interference) 데이터 종합. 제1대구치 교합만으로 저작효율 약 90% 달성; 대합치 없는 구치의 약 20%가 ≥2 mm 정출 (Supraeruption)하나, 정출 정도와 교합간섭 발생은 강한 상관이 없음. 수복 여부는 환자 선호 (Patient Preference)에 따름 — 저작 불편감

- `goldstein-2022-centric-relation-needed-reference-position` [occlusion] (HIGH-no-target, '반론' · 반론)
  - **근거 문장**: 보철학의 중심위 (Centric Relation, CR) 논쟁을 다룬 서술적 리뷰 (초록만) — "CR 폐기" 주장에 대한 반론.
  - ▸ 출발(`goldstein-2022-centric-relation-needed-reference-position`) 세줄: 보철학의 중심위 (Centric Relation, CR) 논쟁을 다룬 서술적 리뷰 (초록만) — "CR 폐기" 주장에 대한 반론. CR은 재현 가능하고 진단·전악 보철 재건에 임상적으로 검증된 기준위이며, 이를 반박하는 임상 연구 없음; 문제의 핵심은 개념이 아니라 CR의 정의 및 기록 방법 합의 부재. 다른 하악 위치를 사용할 경우 별도 명칭 부여 필요 — 포기가 아닌 용어 규율이 논쟁 해결책; 하악와 내 정확한 과두 위치를 특정할 증거 불충분.

- `liu-2025-accuracy-occlusal-contact-zirconia-ai-design` [occlusion] (HIGH-no-target, '뒤집' · 뒤집음)
  - **근거 문장**: AI 설계는 STL 파일 RMS 3.46배 낮고(13±3 vs 45±3 µm, p=.0047), 스캔 파일 RMS 약 6.6배 낮으며(18±2 vs 120±15 µm, p=.0001), 모델 교합면 공간은 1.8배 컸다(p<.05). 모델 변연 간격은 양군 57–92 µm(<120 µm)였으나, 구강 내에서는 AI 332–376 µm vs 디지털 276–341 µm였고 교합면 공간 양상도 모델과 반대로 뒤집혔다.
  - ▸ 출발(`liu-2025-accuracy-occlusal-contact-zirconia-ai-design`) 세줄: 체외 설계 정확도 연구(하악 좌측 제1대구치 모델; 동일 PrintIn DentDesign 소프트웨어로 AI 설계 10개 vs 치과기공사 디지털 설계 10개) + 3명 환자·6개 크라운 임상 예비시험 — 절삭·소결 지르코니아 크라운의 3D 표면 RMS (Root Mean Squared), 인접면 접촉, 교합면 공간 (Occlusal Space), 변연 간격 (Margin Gap) 측정. AI 설계는 STL 파일 RMS 3.46배 낮고(13±3 vs 45±3 µm, p=.0047), 스캔 파일 RM

- `liu-2025-accuracy-occlusal-contact-zirconia-ai-design` [occlusion] (SOFT→didier-2026-occlusal-contacts-ios-vs-carbon-paper-concordance, 'disagree' · 불일치)
  - **근거 문장**: - [[occlusion/didier-2026-occlusal-contacts-ios-vs-carbon-paper-concordance]] — shows digital occlusal-contact reading and articulating paper disagree substantially, a measurement-validity caveat that applies directly to the scanner-derived contact/space values reported here.
  - ▸ 출발(`liu-2025-accuracy-occlusal-contact-zirconia-ai-design`) 세줄: 체외 설계 정확도 연구(하악 좌측 제1대구치 모델; 동일 PrintIn DentDesign 소프트웨어로 AI 설계 10개 vs 치과기공사 디지털 설계 10개) + 3명 환자·6개 크라운 임상 예비시험 — 절삭·소결 지르코니아 크라운의 3D 표면 RMS (Root Mean Squared), 인접면 접촉, 교합면 공간 (Occlusal Space), 변연 간격 (Margin Gap) 측정. AI 설계는 STL 파일 RMS 3.46배 낮고(13±3 vs 45±3 µm, p=.0047), 스캔 파일 RM
  - ▸ 대상(`didier-2026-occlusal-contacts-ios-vs-carbon-paper-concordance`) 세줄: 후향적 단일센터 방법 일치도 연구(Class I 교정 환자 35명, 15–30세, 치아 840개 독립 단위; iTero Element 2 교합도 vs 8µm AccuFilm 카본지; 16개 치면 분석; Cohen kappa 일치도; 브라질): 구강 스캐너 교합도와 임상 카본지 교합 표시의 일치도를 비교했다. 거의 모든 치면에서 iTero 교합도와 카본지의 일치도가 낮았고(대부분 카파 0.07–0.20; 소구치 설측교두 κ 0.38, 제1대구치 근심설측교두 κ 0.27만 "약한 일치"). 스캐너 빨

- `chang-2013-impact-excessive-occlusal-load` [occlusion] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: 교합 과부하 (occlusal overload)에 대한 주위골 (peri-implant bone) 반응 근거는 수준이 낮고 동물연구 결과가 상충하며 생물학적 허용 한계는 미상이나, 고부하 임플란트 주위에서 골재형성 (bone remodeling) 활성 증가는 일관되게 관찰.
  - ▸ 출발(`chang-2013-impact-excessive-occlusal-load`) 세줄: 문헌고찰 (literature review) — Medline·Wiley Online Library 영문 문헌(1991–2011) 중 구강위생 조절 하에 과도한 교합부하 (excessive occlusal load)를 받은 임플란트 주위 골 조건을 보고한 실험·고찰 연구를 검토. 교합 과부하 (occlusal overload)에 대한 주위골 (peri-implant bone) 반응 근거는 수준이 낮고 동물연구 결과가 상충하며 생물학적 허용 한계는 미상이나, 고부하 임플란트 주위에서 골재형성 (bo

- `chang-2013-impact-excessive-occlusal-load` [occlusion] (HIGH-no-target, 'conflicting result' · 상충 결과)
  - **근거 문장**: This 2013 literature review (Journal of Investigative and Clinical Dentistry) examined English-language Medline and Wiley Online Library papers from January 1991 to December 2011 on how peri-implant bone responds when an already osseointegrated dental implant is subjected to excessive occlusal force under a controlled oral hygiene regime. It concludes that knowledge is limited and the level of evi
  - ▸ 출발(`chang-2013-impact-excessive-occlusal-load`) 세줄: 문헌고찰 (literature review) — Medline·Wiley Online Library 영문 문헌(1991–2011) 중 구강위생 조절 하에 과도한 교합부하 (excessive occlusal load)를 받은 임플란트 주위 골 조건을 보고한 실험·고찰 연구를 검토. 교합 과부하 (occlusal overload)에 대한 주위골 (peri-implant bone) 반응 근거는 수준이 낮고 동물연구 결과가 상충하며 생물학적 허용 한계는 미상이나, 고부하 임플란트 주위에서 골재형성 (bo

- `chang-2013-impact-excessive-occlusal-load` [occlusion] (HIGH-far→podaropoulos-2016-bone-reactions-progressive-static-load-dogs, 'conflicting result' · 상충 결과)
  - **근거 문장**: - [[occlusion/podaropoulos-2016-bone-reactions-progressive-static-load-dogs]] / [[occlusion/podaropoulos-2020-progressive-static-load-overloading-dogs]] — dog overloading models of the animal-experimental type whose conflicting results this review reports.
  - ▸ 출발(`chang-2013-impact-excessive-occlusal-load`) 세줄: 문헌고찰 (literature review) — Medline·Wiley Online Library 영문 문헌(1991–2011) 중 구강위생 조절 하에 과도한 교합부하 (excessive occlusal load)를 받은 임플란트 주위 골 조건을 보고한 실험·고찰 연구를 검토. 교합 과부하 (occlusal overload)에 대한 주위골 (peri-implant bone) 반응 근거는 수준이 낮고 동물연구 결과가 상충하며 생물학적 허용 한계는 미상이나, 고부하 임플란트 주위에서 골재형성 (bo

- `fan-2021-patient-reported-outcome-measures-masticatory-function` [occlusion] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: - **Internal inconsistencies in the source.** The paper states item counts ranged from seven to 35, which contradicts Table 1 (SMF is a single global question; FIAQ-key food has 5 items). Table 1 lists 24 instrument rows for the 19 stated PROMs, and Table 4 merges four pairs (FIQ-Japanese, FIQ-Chinese, ICA, SMF) without stating the mapping — merging ICA-1990 with ICA-2020 is questionable given the
  - ▸ 출발(`fan-2021-patient-reported-outcome-measures-masticatory-function`) 세줄: COSMIN 기반 체계적 문헌고찰(5개 데이터베이스, 2021년 3월까지; 23편 연구·19개 환자보고결과측정도구(PROM)·성인 16,886명)로 저작기능(masticatory function) PROM 전체를 평가하고 각 심리측정적 특성을 수정 GRADE로 등급화했다. 어떤 PROM도 모든 특성에서 높은 수준의 근거를 확보하지 못했다; 저작기능설문지(Chewing Function Questionnaire, CFQ)-크로아티아/알바니아판만 COSMIN 범주 A(사용 권고)였고, 식이섭취설문지(F

- `molnar-2022-piezo-bony-wall-vs-rotary-membrane-sinus-rct` [sinus-lift/lateral] (HIGH-no-target, 'Contradict' · 반박·충돌)
  - **근거 문장**: - Contradicts the common preconception (and Geminiani et al.) that piezosurgery is slower than rotary preparation — piezo trended faster on total surgery, window preparation and mucosa preparation time.
  - ▸ 출발(`molnar-2022-piezo-bony-wall-vs-rotary-membrane-sinus-rct`) 세줄: 전향적 무작위 임상·조직학 연구 (Randomized Controlled Trial, RCT; 40명, 군당 20명, 세멜바이스 대학, 부다페스트; NCT04811768): 동일한 소결 우골 이종골 (Xenograft)을 사용해 피에조서저리 (Piezosurgery) + 골벽 재위치 (Bony Wall Repositioning, BW)와 회전기구 절제 + 콜라겐막 피개 (Collagen Membrane, CM)를 비교하고 6개월 트레핀 (Trephine) 생검을 시행. 조직형태계측 가능 생검 29

- `molnar-2022-piezo-bony-wall-vs-rotary-membrane-sinus-rct` [sinus-lift/lateral] (HIGH-no-target, 'contrary to' · 상반된 결과)
  - **근거 문장**: **Histology (qualitative)** — comparable in both arms: new bone deposited on BSM granule surfaces throughout the grafted volume; osteoblast-lined new bone matrix in connective-tissue areas (healing still in progress); macrophages and single multinucleated giant cells at granule surfaces with osteoclasts nearby; no intergranular inflammation; no signs of BSM biodegradation or phagocytosis. No bone 
  - ▸ 출발(`molnar-2022-piezo-bony-wall-vs-rotary-membrane-sinus-rct`) 세줄: 전향적 무작위 임상·조직학 연구 (Randomized Controlled Trial, RCT; 40명, 군당 20명, 세멜바이스 대학, 부다페스트; NCT04811768): 동일한 소결 우골 이종골 (Xenograft)을 사용해 피에조서저리 (Piezosurgery) + 골벽 재위치 (Bony Wall Repositioning, BW)와 회전기구 절제 + 콜라겐막 피개 (Collagen Membrane, CM)를 비교하고 6개월 트레핀 (Trephine) 생검을 시행. 조직형태계측 가능 생검 29

- `grasso-2020-equine-vs-bovine-bone-sinus-augmentation-rct` [sinus-lift/lateral] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: - Places itself explicitly against a contradicting RCT (Di Stefano) and offers a mechanistic explanation (the collagenic component of the equine xenograft) for why the two trials diverge.
  - ▸ 출발(`grasso-2020-equine-vs-bovine-bone-sinus-augmentation-rct`) 세줄: 무작위·평행·이중맹검 임상시험 (단일기관, 로마; 16명 / 23개 측방창 (Lateral Window) 상악동거상술 — 탈단백말골무기질 (Deproteinized Equine Bone Mineral, DEBM) 12개, 무기질우골 (Anorganic Bovine Bone, ABB) 11개; 치유 6개월; 트레핀 생검 23개) — 입자 크기 0.5–1 mm로 동일한 두 무기질 이종골을 임플란트 식립 전에 비교. 신생골 (New Bone, NB) 비율은 군간 유의차 없음(DEBM 22.20 ± 7.

- `correia-2021-porcine-xenograft-vs-autograft-sinus-lift-rct` [sinus-lift/lateral] (HIGH-no-target, 'in contrast to' · 대조)
  - **근거 문장**: - Documents **complete absence of inflammation or foreign-body reaction** at 6 months for a collagenated porcine xenograft, in contrast to inflammatory infiltrates reported for biphasic calcium phosphate, calcium sulphate, coral HA and bioactive glass.
  - ▸ 출발(`correia-2021-porcine-xenograft-vs-autograft-sinus-lift-rct`) 세줄: 삼중맹검 무작위 split-mouth 임상시험 (연속 12명, 상악동 24개; 포르투갈 포르투, 2013–2017): 2단계 측방창 상악동거상술에서 하악 자가골 (Autogenous Bone, AB) 대 콜라겐 함유 돼지 이종골 (Xenograft) Osteobiol MP3를 6개월 CT·천공 생검 조직형태계측으로 비교. 조직높이 증가는 자가골 7.81 ± 2.34 mm vs 이종골 8.71 ± 2.15 mm (p = 0.26; 재료 효과 p = 0.240, 시간 효과 p < 0.001, 상호작용

- `akbari-2022-maxillary-sinus-mucosal-thickening-ridge-height` [sinus-lift/lateral] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: Findings contradict Maska 2017 (no ridge-height association), which may reflect population differences (a wiki comparison). The perforation thresholds the paper mentions (lowest risk at 1.5–2 mm; higher below 0.8 or above 3 mm) are cited from earlier literature, not measured here.
  - ▸ 출발(`akbari-2022-maxillary-sinus-mucosal-thickening-ridge-height`) 세줄: 후향적 콘빔CT(Cone-Beam CT, CBCT) 연구 (임플란트 후보 141명, 240 상악동 — 양측 99·편측 42): 이란 코호트에서 잔존 치조제 높이(Residual Ridge Height)와 슈나이더 막 점막비후(Mucosal Thickening) 상관 분석. 잔존 치조제 높이가 낮을수록 점막이 두꺼웠다(제2소구치 P=0.046, 제1대구치 P=0.012). 점막비후는 남성에서 많았고(P=0.018/0.001), 편평형 53.7%·용종형 12.1%였으며, 개구부 복합체가 막힌 상악동은

- `akbari-2022-maxillary-sinus-mucosal-thickening-ridge-height` [sinus-lift/lateral] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: Maska 2017의 연관 없음 결과와 상충 (인구집단 차이 가능성); 천공 위험 기준(1.5–2 mm 최저, 0.8 mm 미만·3 mm 초과 증가)은 이 연구의 측정값이 아니라 저자가 인용한 선행 문헌이다.
  - ▸ 출발(`akbari-2022-maxillary-sinus-mucosal-thickening-ridge-height`) 세줄: 후향적 콘빔CT(Cone-Beam CT, CBCT) 연구 (임플란트 후보 141명, 240 상악동 — 양측 99·편측 42): 이란 코호트에서 잔존 치조제 높이(Residual Ridge Height)와 슈나이더 막 점막비후(Mucosal Thickening) 상관 분석. 잔존 치조제 높이가 낮을수록 점막이 두꺼웠다(제2소구치 P=0.046, 제1대구치 P=0.012). 점막비후는 남성에서 많았고(P=0.018/0.001), 편평형 53.7%·용종형 12.1%였으며, 개구부 복합체가 막힌 상악동은

- `sartori-2003-msfa-bio-oss-10year-case-report` [sinus-lift/lateral] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: Sartori 등(2003)은 단일 환자에서 Bio-Oss 단독 상악동 거상 후 8개월·2년·10년에 동일 부위에서 trephine biopsy를 얻어 histomorphometry를 시행했다. 결과는 골 조직(골수강 포함) 비율이 29.8% → 69.7% → 86.7%로 단조 증가하고, Bio-Oss 입자는 그에 따라 70% → 30% → 13%로 진행성 흡수됐다. 단일 환자라는 결정적 한계가 있으나 10년 시간 trajectory의 인체 데이터는 매우 드물어, Bio-Oss의 "장기적으로 점진 흡수된다" 명제의 historical 근거. 단, Mordenfeld 2010(n=11, 11년 시점)에서는 "Bio-Oss 입자가 흡수되지 않는다"는 반대 결론이 나옴 — 두 논문의 상충은 graft 조성 차이(
  - ▸ 출발(`sartori-2003-msfa-bio-oss-10year-case-report`) 세줄: 단일 환자 증례보고: Bio-Oss 단독 상악동거상술 (Maxillary Sinus Floor Augmentation, MSFA) 후 8개월·2년·10년 시점 연속 트레핀 생검 (Trephine Biopsy) 조직형태계측 — 인체 장기 MSFA 리모델링 궤적을 기록한 매우 드문 연구. 골조직 (골수강 포함) 비율 29.8% → 69.7% → 86.7%로 단조 증가; Bio-Oss 입자 ~70% → ~30% → ~13% [계산]로 점진적 감소 — 10년에 걸친 완만하지만 진행적인 흡수 시사. Mor

- `dima-2026-sinus-plate-augmentation-method-spam` [sinus-lift/lateral] (SOFT→schiavon-2022-bone-lid-technique-lateral-sinus, 'whereas' · 반면(대조))
  - **근거 문장**: - [[sinus-lift/lateral/schiavon-2022-bone-lid-technique-lateral-sinus]] — same donor bone (the lateral window plate) but the opposite destination: the bone lid is repositioned over the antrostomy as a barrier, whereas SPAM re-fixes it laterally as an onlay shield over a xenograft.
  - ▸ 출발(`dima-2026-sinus-plate-augmentation-method-spam`) 세줄: 증례군 연구 (n = 8명, 임플란트 24개) — 상악 후방부 Class C 수평 흡수 증례에서 상악동 골판 골증대법 (Sinus-Plate Augmentation Method, SPAM)을 소개: 측방 상악동 골창의 전정측 피질골판을 압전기구로 채취해 8–10 mm 나사로 재고정하여 자가골 측방 차폐판으로 사용하고, 그 아래를 입자형 이종골로 채우면서 동시에 측방 상악동거상술 (Lateral Sinus Lift)과 임플란트 식립을 시행. 콘빔 전산화 단층촬영 (Cone-Beam CT, CBCT)
  - ▸ 대상(`schiavon-2022-bone-lid-technique-lateral-sinus`) 세줄: 체계적 문헌고찰+메타분석(PRISMA, PROSPERO CRD42020184317) — 동물실험 5편(토끼 4, 양 1) + 임상연구 2편(RCT 1, 환자-대조군 1연구; 골개(Bone Lid) 15례, 임플란트 122개), 2022년 4월까지 검색, 측방 상악동거상술(Lateral Sinus Lift) 시 절제한 골창을 원위치로 되돌려 덮는 골개(Bone Lid) 술식을 평가. 무작위효과모형 메타분석(동물실험 3편)에서 골개군이 흡수성 차폐막(Resorbable Membrane)군보다 신생골 

- `khijmatgar-2023-residual-bone-height-new-bone-sinus-nma` [sinus-lift/lateral] (HIGH-no-target, '뒤집' · 뒤집음)
  - **근거 문장**: 순위가 RBH에 따라 뒤집히는 것이 이 논문의 핵심이지만 모든 재료의 근거수준 (GRADE)이 낮고 신뢰구간이 0을 가로지르므로, "RBH에 따라 이식재를 조건화하라"는 방향의 근거이지 특정 이식재의 승자 선언은 아니다.
  - ▸ 출발(`khijmatgar-2023-residual-bone-height-new-bone-sinus-nma`) 세줄: 네트워크 메타분석 (Network Meta-Analysis, NMA; PROSPERO CRD42022331993; 4개 데이터베이스, 2022-12-31까지): 무작위 대조 시험 (Randomized Controlled Trial, RCT) 67편·환자 1955명·측방 상악동거상술 2405건을 잔존골높이 (Residual Bone Height, RBH) 4 mm에서 **두 개의 별도 네트워크로 분리**해 자가골·이종골·동종골·합성골·생물활성제·히알루론산 및 조합의 신생골 (New Bone Form

- `zhu-2025-vista-gingival-recession-sr-ma` [periodontics] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: - Internal inconsistencies: 226 patients/526 teeth (abstract, discussion) vs 266/536 (Results); a Miller III/RT2 trial counted despite Miller I/II eligibility; contradictory subgroup-heterogeneity statement for CAL; asserts no publication bias while reporting asymmetric funnels.
  - ▸ 출발(`zhu-2025-vista-gingival-recession-sr-ma`) 세줄: 14개 연구(RCT 12편 + 비무작위 비교임상연구 2편, 정량분석 13편; 초록 기준 226명·526치아, Miller I/II급 퇴축 대부분 다발성, 추적 6-18개월)의 체계적 문헌고찰·메타분석 — 전정절개 골막하 터널 접근법 (Vestibular Incision Subperiosteal Tunnel Access, VISTA)에 PRF·결합조직이식편 (Connective Tissue Graft, CTG)·콜라겐막·무세포진피기질 (Acellular Dermal Matrix, ADM)을 병용한 

- `wang-2025-long-term-clinical-outcomes-of` [periodontics] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: > The abstract lists the GTR-vs-OFD intervals as "0.06–3.10" (CAL) and "0.22–1.99" (PD), which would exclude zero and seem to contradict the non-significant p-values. The full-text Results give the signed intervals: CAL -1.52 [-3.10; 0.06] and PD -0.89 [-1.99; 0.22]. Both include zero, consistent with p = 0.0601 and p = 0.1152. The abstract simply dropped the minus signs; there is no CI-vs-p incon
  - ▸ 출발(`wang-2025-long-term-clinical-outcomes-of`) 세줄: 체계적 문헌고찰 + 메타분석 (SR+MA; Periodontol 2000, 2025; PRISMA, PROSPERO CRD420250650648): 5년 이상 추적한 깊은 골내결손 (≥3 mm) 재생술 RCT를 검색해 1159건 중 17편 선정 (15개 고유 시험의 적격 코호트 33개; 환자 356명, 결손 501개), 평균 추적 9.32 ± 4.75년 (5-20년); 편향위험 낮음 0편, 높음 4편. 5년 이상에서 조직유도재생술 (Guided Tissue Regeneration, GTR)은 기저

- `wang-2025-long-term-clinical-outcomes-of` [periodontics] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: - Abstract-vs-full-text discrepancies: the abstract dropped the minus signs of the GTR-vs-OFD CIs (see warning above); the Conclusion states CAL and PD show "a nonsignificant trend" versus baseline, contradicting Results where both are significant (3.27 mm, 4.04 mm; p < 0.0001); the Conclusion also calls REC an improvement "in recession reduction" while Results report a pooled recession value of 0
  - ▸ 출발(`wang-2025-long-term-clinical-outcomes-of`) 세줄: 체계적 문헌고찰 + 메타분석 (SR+MA; Periodontol 2000, 2025; PRISMA, PROSPERO CRD420250650648): 5년 이상 추적한 깊은 골내결손 (≥3 mm) 재생술 RCT를 검색해 1159건 중 17편 선정 (15개 고유 시험의 적격 코호트 33개; 환자 356명, 결손 501개), 평균 추적 9.32 ± 4.75년 (5-20년); 편향위험 낮음 0편, 높음 4편. 5년 이상에서 조직유도재생술 (Guided Tissue Regeneration, GTR)은 기저

- `squier-1981-keratinization-sulcular-epithelium` [periodontics] (HIGH-no-target, '반박' · 반박)
  - **근거 문장**: 내러티브 리뷰 (J Periodontol, 1981; 4쪽) — 열구/접합상피 (Sulcular/Junctional Epithelium) 를 각화시키면 세균 항원 장벽이 강화된다는 당시 통설을 반박; 이용 가능한 투과성·부착 생물학 문헌 종합, 자체 실험 데이터 없음.
  - ▸ 출발(`squier-1981-keratinization-sulcular-epithelium`) 세줄: 내러티브 리뷰 (J Periodontol, 1981; 4쪽) — 열구/접합상피 (Sulcular/Junctional Epithelium) 를 각화시키면 세균 항원 장벽이 강화된다는 당시 통설을 반박; 이용 가능한 투과성·부착 생물학 문헌 종합, 자체 실험 데이터 없음. 비각화 상피도 일부 물질에 대한 저항성이 있어 각화가 불투과성의 필수조건이 아님; 더 중요하게는 치아부착 (Epithelial Attachment) 이 미분화(비각화) 세포의 특성이므로, 각화 유도 시 부착 상실이 예상됨 — 생물학

- `benfenati-2026-dgg-vs-sctg-recession-sr-ma` [periodontics] (HIGH-no-target, 'in contrast to' · 대조)
  - **근거 문장**: - Restricts the DGG vs SCTG comparison to direct randomized head-to-head evidence, in contrast to the earlier Tavelli 2019 review that pooled the two techniques across separate arms (not held in this wiki).
  - ▸ 출발(`benfenati-2026-dgg-vs-sctg-recession-sr-ma`) 세줄: PROSPERO 등록(1108275) 체계적 문헌고찰·메타분석 — RT1(Miller I/II) 치은퇴축에서 탈상피 치은이식편(De-epithelialized Gingival Graft, DGG)과 상피하 결합조직이식편(Subepithelial Connective Tissue Graft, SCTG)을 직접 비교한 RCT 6편(환자 221명; CAF 4편·터널 1편·Nelson/Langer 1편, 추적 6–12개월). 평균 근면피복(mean Root Coverage, mRC)은 차이 없음(k=4; 

- `ifrim-2026-edta-air-polishing-root-surface-sem` [periodontics/non-surgical-instrumentation] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: EDTA+에어폴리싱 분말 추가가 SRP+EDTA 대비 스미어층을 줄이지 못했고 에리스리톨은 기구흔-균열 상충을 초래; 그룹당 치아 2개의 탐색적 연구로 임상 프로토콜 변경 전 확증 연구 필요.
  - ▸ 출발(`ifrim-2026-edta-air-polishing-root-surface-sem`) 세줄: 치주염 발치치 10개(시편 20개) SEM 인비트로 연구: 3가지 치근면 처리 프로토콜 — SRP+EDTA(S), SRP+에리스리톨 에어폴리싱+EDTA(Se), SRP+글라이신 에어폴리싱+EDTA(Sg) — 를 기구흔·균열·스미어층(smear layer) 순서 점수로 비교. 에리스리톨 에어폴리싱은 기구흔 감소(Se<S, p=0.001)하나 균열 증가(Se>S, p=0.001); 글라이신은 SRP+EDTA와 유의 차 없음; 스미어층 점수는 프로토콜 간 유의차 없음(p=0.950); CEJ는 기구흔에

- `jeong-2022-efficacy-of-tooth-brushing-via` [periodontics/oral-hygiene-instruction] (SOFT→zini-2026-electric-vs-manual-toothbrush-children-plaque-rct, 'whereas' · 반면(대조))
  - **근거 문장**: - [[periodontics/oral-hygiene-instruction/zini-2026-electric-vs-manual-toothbrush-children-plaque-rct]] — same age group and the same Turesky-modified Quigley-Hein index family, but tests the brush itself (electric vs manual, 4 weeks) whereas this paper tests the instruction method; Zini found a significant electric advantage, this trial found no difference between instruction methods.
  - ▸ 출발(`jeong-2022-efficacy-of-tooth-brushing-via`) 세줄: 병행군 무작위대조시험 (Randomized Controlled Trial, RCT; 6–12세 학령기 아동 42명, 군당 21명; 치은염 증상 및 기저 터레스키 변형 퀴글리-하인 치태지수 (Turesky-modified Quigley-Hein index) >1.5; 연세대학교 치과병원·서울 보건소 2곳): 3차원 동작 인식 실시간 음성 피드백 스마트 칫솔·스마트 거울 (Smart Toothbrush and Smart Mirror, STM) 시스템 칫솔질 교육 (Toothbrushing Instru
  - ▸ 대상(`zini-2026-electric-vs-manual-toothbrush-children-plaque-rct`) 세줄: 4주 검사자-맹검 병렬군 RCT (n=60, 6–10세; Hadassah–Hebrew University, 이스라엘; 2025년 1–2월): 첨단 회전-진동(OR) 전동칫솔(Oral-B iO2+Gentle Care) vs 수동칫솔(Paro Junior Soft), 1,450 ppm 불소 치약 1일 2회. 전동칫솔이 전악 치면세균막(TQHPI) 51% 더 감소(조정 변화 0.670 vs 0.444; p=0.003); 모든 하위부위 유의하게 더 큰 감소: 설면 +64.3%, 인접면 +52.4%, 구치

- `mcmillan-2016-interventions-treating-burning-mouth` [oral-medicine/burning-mouth-syndrome] (HIGH-no-target, 'refut' · 반증)
  - **근거 문장**: Overall insufficient evidence to support or refute any intervention for BMS; all outcomes graded very low quality due to high risk of bias in 18/23 trials and small sample sizes.
  - ▸ 출발(`mcmillan-2016-interventions-treating-burning-mouth`) 세줄: 코크란 체계적 문헌고찰(SR), 23개 RCT(1,121명, 여성 83%)를 대상으로 구강작열감증후군(BMS) 치료 중재 vs 위약 비교 — 증상 완화 및 삶의 질(QoL) 평가. 전자기파(1 RCT, 58명), 국소 벤조디아제핀/클로나제팜(2 RCT, 111명), 물리적 차단(1 RCT, 50명), 항경련제/가바펜틴(1 RCT, 100명)에서 단기 증상 완화 '매우 낮은 질' 근거 확인; 심리치료(1 RCT, 30명), 캡사이신 구강세척(1 RCT, 18명), 국소 클로나제팜(1 RCT, 66명

- `mcmillan-2016-interventions-treating-burning-mouth` [oral-medicine/burning-mouth-syndrome] (HIGH-no-target, '반박' · 반박)
  - **근거 문장**: 전체적으로 **모든 중재에 대해 매우 낮은 질 근거**(GRADE ⊕⊝⊝⊝)만 존재, 23개 중 18개 연구가 높은 비뚤림 위험 — 현재 어떤 BMS 치료도 지지하거나 반박할 충분한 근거 **없음**.
  - ▸ 출발(`mcmillan-2016-interventions-treating-burning-mouth`) 세줄: 코크란 체계적 문헌고찰(SR), 23개 RCT(1,121명, 여성 83%)를 대상으로 구강작열감증후군(BMS) 치료 중재 vs 위약 비교 — 증상 완화 및 삶의 질(QoL) 평가. 전자기파(1 RCT, 58명), 국소 벤조디아제핀/클로나제팜(2 RCT, 111명), 물리적 차단(1 RCT, 50명), 항경련제/가바펜틴(1 RCT, 100명)에서 단기 증상 완화 '매우 낮은 질' 근거 확인; 심리치료(1 RCT, 30명), 캡사이신 구강세척(1 RCT, 18명), 국소 클로나제팜(1 RCT, 66명

- `mcmillan-2016-interventions-treating-burning-mouth` [oral-medicine/burning-mouth-syndrome] (HIGH-no-target, 'refut' · 반증)
  - **근거 문장**: This Cochrane Intervention Review (Cochrane Oral Health Group) updated previous versions (2000, 2005) to evaluate the effectiveness and safety of any intervention versus placebo for managing burning mouth syndrome (BMS). The review included 23 randomized controlled trials (1,121 participants, predominantly female) published between 1995 and 2015. Interventions were categorized into nine groups: an
  - ▸ 출발(`mcmillan-2016-interventions-treating-burning-mouth`) 세줄: 코크란 체계적 문헌고찰(SR), 23개 RCT(1,121명, 여성 83%)를 대상으로 구강작열감증후군(BMS) 치료 중재 vs 위약 비교 — 증상 완화 및 삶의 질(QoL) 평가. 전자기파(1 RCT, 58명), 국소 벤조디아제핀/클로나제팜(2 RCT, 111명), 물리적 차단(1 RCT, 50명), 항경련제/가바펜틴(1 RCT, 100명)에서 단기 증상 완화 '매우 낮은 질' 근거 확인; 심리치료(1 RCT, 30명), 캡사이신 구강세척(1 RCT, 18명), 국소 클로나제팜(1 RCT, 66명

- `mcmillan-2016-interventions-treating-burning-mouth` [oral-medicine/burning-mouth-syndrome] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: | Short-term symptom relief — dietary supplements (alpha-lipoic acid) | Insufficient/contradictory — very low quality |
  - ▸ 출발(`mcmillan-2016-interventions-treating-burning-mouth`) 세줄: 코크란 체계적 문헌고찰(SR), 23개 RCT(1,121명, 여성 83%)를 대상으로 구강작열감증후군(BMS) 치료 중재 vs 위약 비교 — 증상 완화 및 삶의 질(QoL) 평가. 전자기파(1 RCT, 58명), 국소 벤조디아제핀/클로나제팜(2 RCT, 111명), 물리적 차단(1 RCT, 50명), 항경련제/가바펜틴(1 RCT, 100명)에서 단기 증상 완화 '매우 낮은 질' 근거 확인; 심리치료(1 RCT, 30명), 캡사이신 구강세척(1 RCT, 18명), 국소 클로나제팜(1 RCT, 66명

- `jaiswal-2024-sinus-irrigation-as-an-adjunctive` [oral-medicine/odontogenic-sinusitis] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: **Caveats from the text itself**: the prose lists implant cases as 3 perforation + 3 fixture removal + 1 peri-implantitis, whereas Table 2 gives 4 + 2 + 1; the "other" group description is partly contradictory. The authors suggest opacity rose in some implant and graft cases because bone particles were not easily washed out. Limitations named by the authors: retrospective, small sample, short long
  - ▸ 출발(`jaiswal-2024-sinus-irrigation-as-an-adjunctive`) 세줄: 후향적 단일기관 증례군 연구(n=21, 부산대학교치과병원, 2016–2022): 항생제에 호전되지 않은 치성 상악동염 (Odontogenic Maxillary Sinusitis, OMS) 환자에게 구강내 소형 측방창(small lateral window) 상악동 세척술을 시행하고 최소 2개월 추적. CBCT 불투명도(radiopacity)는 21명 중 16명(76.1%)에서 감소(2명 불변, 3명 증가), 평균 감소율 40.15%; 증상은 17명(80.9%)에서 호전되었고 악화는 없었음; 발치 관

- `tait-2018-budesonide-saline-irrigation-chronic-rhinosinusitis` [oral-medicine/odontogenic-sinusitis] (HIGH-no-target, 'contrary to' · 상반된 결과)
  - **근거 문장**: 4. **Practice-changing subgroup signal**: Budesonide irrigation may benefit *non-surgical* CRS patients (contrary to prior belief that surgical opening is needed for topical delivery).
  - ▸ 출발(`tait-2018-budesonide-saline-irrigation-chronic-rhinosinusitis`) 세줄: 이중맹검 위약대조 RCT (무작위 80명, 완료 61명)로 만성부비동염 환자에게 30일간 대용량 저압 생리식염수 세척에 부데소니드 1mg/일을 추가한 효과 평가. SNOT-22 평균 개선도 부데소니드군 20.7점 vs 식염수군 13.6점, 평균 차이 7점 (95% CI −2∼16, Cohen d=0.39). 임상적 의미 있는 개선(MCID ≥9점) 달성률 부데소니드 79% vs 식염수 59% (차이 20%, 95% CI −2.5%∼42.5%), 내시경 점수도 3.4 vs 2.7점 개선.

- `namuangchan-2023-iodine-mouthwash-oral-mucositis-ccrt-rct` [oral-medicine/mucositis] (HIGH-no-target, 'refut' · 반증)
  - **근거 문장**: The study failed to demonstrate statistically significant superiority of IS mouthwash over NSS for preventing CCRT-induced OM, likely due to small sample size and possibly insufficient iodine concentration. Larger-scale studies are warranted to confirm or refute any potential benefit.
  - ▸ 출발(`namuangchan-2023-iodine-mouthwash-oral-mucositis-ccrt-rct`) 세줄: 본 연구는 태국 콘켄 대학에서 2019년 1월부터 12월까지 수행된, 단일기관, 전향적, 이중맹검, 무작위대조 임상시험으로, 동시항암방사선치료(CCRT)를 받는 두경부암 환자 20명(1:1 배정)을 대상으로 자체 제조한 요오드 용액(IS) 가글의 구강점막염(OM) 예방 효과를 정상 생리식염수(NSS)와 비교 평가하였다. 1차 평가변수는 주간 구강점막염 평가 척도(OMAS) 점수로, CCRT 시작 전부터 치료 종료 4주 후까지 측정되었다. IS군과 NSS군 간 주간 평균 OMAS 점수(전체 평균 차

- `gupta-2023-prevalence-distribution-oral-mucosal-nepal` [oral-medicine/normal-variants] (HIGH-far→normal-variants, '대비되는' · 대비)
  - **근거 문장**: 정상범주 구강내 병소(Fordyce granules, linea alba 등) 전용 서브카테고리 [[oral-medicine/normal-variants]] 신설의 근거 논문. 16,572명 규모의 대표 cross-sectional 자료로 Fordyce's granules(8.84%), linea alba(연령별 최대 37.21%), frictional keratosis 등 normal variant의 병원 기반 유병률을 제공해 케이스 단위 보고([[oral-medicine/normal-variants/baklouti-2023-whitish-patches-buccal-mucosa-dermoscopy]])와 대비되는 역학적 기준선 역할.
  - ▸ 출발(`gupta-2023-prevalence-distribution-oral-mucosal-nepal`) 세줄: 네팔 라릿푸르 3차 치과병원 외래 환자 16,572명 후향적 단면 기록 검토(2016–2019년; WHO 진단 가이드 기반) — 병원 외래 기록 기반의 구강점막병소·정상 변이 기초 자료(인구 기반 아님). 구강점막병소(OML) 21.08%; 양성 정상 변이 13.96% — 가장 흔한 정상 변이: 마찰성 각화증·교흔(linea alba)·포다이스 그래뉼(8.84%); 정상 변이의 80.10%가 협점막(buccal mucosa)에 위치. 포다이스 그래뉼 유병률은 연구 간 1.2–82.8%로 극변동 —

- `ron-canelos-2026-immediate-versus-delayed-dental-implant` [immediate-implant] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: 즉시식립 vs 지연식립 논쟁을 겨냥한 최초 등록 우산논문으로, 생존·성공·실패·합병증·환자보고결과(PROM)·수술시간을 서술적으로 종합해 위키가 보유한 상충적 SR 결과(생존 차이 없음 vs IIP 실패↑)를 한 층 위에서 맥락화할 계획.
  - ▸ 출발(`ron-canelos-2026-immediate-versus-delayed-dental-implant`) 세줄: 우산논문(umbrella review) **계획서** (PRISMA-P, OSF GZ3DR, BMJ Open 2026;16:e119635) — 발치 후 즉시식립(Immediate Implant Placement, IIP, Type I, ≤10일) vs 지연식립(Type IV, 4–6개월) 비교 체계적 문헌고찰(±메타분석)들을 통합해 재평가할 프로토콜. 결과 수치는 아직 없음: 2026년 9월 MEDLINE/Embase/Scopus/Web of Science/LILACS/Cochrane + 회색문헌

- `ron-canelos-2026-immediate-versus-delayed-dental-implant` [immediate-implant] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: This BMJ Open protocol (Ron Canelos/Magrin group, UFSC Brazil + UDLA Ecuador + University of Zurich) registers the first umbrella review dedicated to immediate versus delayed dental implant placement. It will include systematic reviews with or without meta-analysis comparing Type I (immediate, ≤10 days after extraction) with Type IV (delayed, 4–6 months) placement, excluding reviews where early ty
  - ▸ 출발(`ron-canelos-2026-immediate-versus-delayed-dental-implant`) 세줄: 우산논문(umbrella review) **계획서** (PRISMA-P, OSF GZ3DR, BMJ Open 2026;16:e119635) — 발치 후 즉시식립(Immediate Implant Placement, IIP, Type I, ≤10일) vs 지연식립(Type IV, 4–6개월) 비교 체계적 문헌고찰(±메타분석)들을 통합해 재평가할 프로토콜. 결과 수치는 아직 없음: 2026년 9월 MEDLINE/Embase/Scopus/Web of Science/LILACS/Cochrane + 회색문헌

- `cosyn-2019-immediate-vs-delayed-single-implant-sr-ma` [immediate-implant] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: 탐침깊이(WMD 0.43 mm, p=0.35)와 분홍심미점수 (Pink Aesthetic Score, PES; 표준화 WMD −0.03, p=0.88)는 유사했으나 변연골소실 (Marginal Bone Loss, MBL)·연조직 후퇴 자료는 상충·고편향 — 즉시식립의 편의성을 조기 실패 위험과 경·연조직 이식 필요성에 비추어 판단해야 함.
  - ▸ 출발(`cosyn-2019-immediate-vs-delayed-single-implant-sr-ma`) 세줄: 체계적 문헌고찰+메타분석 (PRISMA; 2018년 5월까지 검색, 2,589개 제목): 무작위대조시험 (Randomized Controlled Trial, RCT) 3편과 비무작위대조연구 (Non-Randomized controlled Study, NRS) 5편, 종료 시점 단일 임플란트 473개(즉시식립 233, 지연식립 240; 추적 12~96개월). 한 RCT는 위험도가 불명확, 나머지는 모두 높음. 즉시식립 생존율(94.9%)이 지연식립(98.9%)보다 유의하게 낮음(실패율 5.1% vs

- `cosyn-2019-immediate-vs-delayed-single-implant-sr-ma` [immediate-implant] (HIGH-far→tonetti-2017-immediate-vs-delayed-implant-timing-rct, '상반된' · 상반)
  - **근거 문장**: 단일치아 (single-tooth) 즉시식립 (Immediate Implant Placement, IIP) vs 지연식립 (Delayed Implant Placement, DIP) 비교 근거를 보강하기 위해 인제스트. 기존 [[immediate-implant/mello-2017-immediate-fresh-extraction-vs-delayed-healed-socket-sr-ma]](단일·다수 임플란트 혼합, 생존율·변연골소실·탐침깊이만 평가)와 [[immediate-implant/garcia-sanchez-2022-immediate-vs-delayed-implant-placement-sr-ma]](RCT 중심, 생존율 유의차 없음)가 같은 임상 질문에 상반된 결론을 내고 있어, **단일치아만을 대상으로 하
  - ▸ 출발(`cosyn-2019-immediate-vs-delayed-single-implant-sr-ma`) 세줄: 체계적 문헌고찰+메타분석 (PRISMA; 2018년 5월까지 검색, 2,589개 제목): 무작위대조시험 (Randomized Controlled Trial, RCT) 3편과 비무작위대조연구 (Non-Randomized controlled Study, NRS) 5편, 종료 시점 단일 임플란트 473개(즉시식립 233, 지연식립 240; 추적 12~96개월). 한 RCT는 위험도가 불명확, 나머지는 모두 높음. 즉시식립 생존율(94.9%)이 지연식립(98.9%)보다 유의하게 낮음(실패율 5.1% vs

- `cosyn-2019-immediate-vs-delayed-single-implant-sr-ma` [immediate-implant] (AMBIG→patel-2023-immediate-vs-delayed-implant-survival-sr-ma, '상반된' · 상반)
  - **근거 문장**: 단일치아 (single-tooth) 즉시식립 (Immediate Implant Placement, IIP) vs 지연식립 (Delayed Implant Placement, DIP) 비교 근거를 보강하기 위해 인제스트. 기존 [[immediate-implant/mello-2017-immediate-fresh-extraction-vs-delayed-healed-socket-sr-ma]](단일·다수 임플란트 혼합, 생존율·변연골소실·탐침깊이만 평가)와 [[immediate-implant/garcia-sanchez-2022-immediate-vs-delayed-implant-placement-sr-ma]](RCT 중심, 생존율 유의차 없음)가 같은 임상 질문에 상반된 결론을 내고 있어, **단일치아만을 대상으로 하
  - ▸ 출발(`cosyn-2019-immediate-vs-delayed-single-implant-sr-ma`) 세줄: 체계적 문헌고찰+메타분석 (PRISMA; 2018년 5월까지 검색, 2,589개 제목): 무작위대조시험 (Randomized Controlled Trial, RCT) 3편과 비무작위대조연구 (Non-Randomized controlled Study, NRS) 5편, 종료 시점 단일 임플란트 473개(즉시식립 233, 지연식립 240; 추적 12~96개월). 한 RCT는 위험도가 불명확, 나머지는 모두 높음. 즉시식립 생존율(94.9%)이 지연식립(98.9%)보다 유의하게 낮음(실패율 5.1% vs

- `cosyn-2019-immediate-vs-delayed-single-implant-sr-ma` [immediate-implant] (AMBIG→pommer-2021-maxillary-single-tooth-timing-protocols-sr-ma, '상반된' · 상반)
  - **근거 문장**: 단일치아 (single-tooth) 즉시식립 (Immediate Implant Placement, IIP) vs 지연식립 (Delayed Implant Placement, DIP) 비교 근거를 보강하기 위해 인제스트. 기존 [[immediate-implant/mello-2017-immediate-fresh-extraction-vs-delayed-healed-socket-sr-ma]](단일·다수 임플란트 혼합, 생존율·변연골소실·탐침깊이만 평가)와 [[immediate-implant/garcia-sanchez-2022-immediate-vs-delayed-implant-placement-sr-ma]](RCT 중심, 생존율 유의차 없음)가 같은 임상 질문에 상반된 결론을 내고 있어, **단일치아만을 대상으로 하
  - ▸ 출발(`cosyn-2019-immediate-vs-delayed-single-implant-sr-ma`) 세줄: 체계적 문헌고찰+메타분석 (PRISMA; 2018년 5월까지 검색, 2,589개 제목): 무작위대조시험 (Randomized Controlled Trial, RCT) 3편과 비무작위대조연구 (Non-Randomized controlled Study, NRS) 5편, 종료 시점 단일 임플란트 473개(즉시식립 233, 지연식립 240; 추적 12~96개월). 한 RCT는 위험도가 불명확, 나머지는 모두 높음. 즉시식립 생존율(94.9%)이 지연식립(98.9%)보다 유의하게 낮음(실패율 5.1% vs

- `zaki-2021-bone-substitute-materials-immediate-implant-sr-ma` [immediate-implant/gap-grafting] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: 즉시식립 gap 이식은 협측골·심미 보존에 유효하나 합병증 증가 상충(trade-off)을 고려해야 하며, gap 이식 결정의 참고 근거.
  - ▸ 출발(`zaki-2021-bone-substitute-materials-immediate-implant-sr-ma`) 세줄: SR+MA (RCT 20편, 848명·916부위): 즉시식립 임플란트–소켓 gap에 골대체재(Bone Substitute Material, BSM) 이식 vs 비이식 비교. BSM 이식이 수평 협측골 흡수 감소(MD −0.52 mm)와 심미점수 개선(MD +1.49)에 유의; 임플란트 실패율에는 차이 없음(RR 0.92); 반면 합병증 증가(RR 3.50, 확실성 매우 낮음, 대부분 경미); 심미·골흡수 결과의 확실성은 중등도. 즉시식립 gap 이식은 협측골·심미 보존에 유효하나 합병증 증가 상충

- `sanz-2017-bone-graft-gap-immediate-implant-rct` [immediate-implant/gap-grafting] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: > Corrected 2026-12-23 against the held original: sample size (n=20), 12-month CBCT follow-up, −0.46 vs −0.84 mm, 100% survival and the ≥3 mm gap threshold were removed because they contradict or are absent from the held abstract.
  - ▸ 출발(`sanz-2017-bone-graft-gap-immediate-implant-rct`) 세줄: 상악 전치부 즉시식립 임플란트와 발치와 내벽 사이 간극에 10% 콜라겐 함유 소유래골 (DBBM-C)을 충전한 효과를 본 무작위 대조시험, 86명(군당 43명); 초록만 보유. 16주 후 협측 수평 치조제 감소는 이식군 1.1 mm(29%), 비이식군 1.6 mm(38%)(P=0.02); 전치부와 얇은 협측 골판에서 차이가 더 큼. 간극 이식은 수평 흡수를 줄이지만 막지는 못함; 이식 여부를 정할 간극 폭 임계값은 초록에 없음.

- `de-oliveira-neto-2019-immediate-dental-implants-placed-into` [immediate-implant/infected-socket] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: The authors conclude infection is a real failure risk factor, but the CI lower bound is 1.04, all studies are non-randomized two-group designs at unclear-to-high risk of bias, and infected sites were pooled without acute/chronic or endodontic/periodontal stratification — which contradicts later, larger syntheses reporting no survival difference.
  - ▸ 출발(`de-oliveira-neto-2019-immediate-dental-implants-placed-into`) 세줄: SR+MA (PROSPERO CRD42018092156; 2018년 5월까지 7개 DB; 사람 임상연구 8편·임플란트 935개; Cochrane 비뚤림 위험 전반 불명확, 참여자·시술자 눈가림은 전 연구 high risk)로, 항생제 투여·추적 1년 이상·전신질환 없는 환자만 포함해 감염 vs 비감염 발치와 즉시식립을 비교. 감염 부위의 임플란트 실패 위험비 2.99 (95% CI 1.04–8.56, p=0.04, I²=0%), 연구별 생존율 90.8–100%; 변연골 소실(MD −0.03 mm)

- `de-oliveira-neto-2019-immediate-dental-implants-placed-into` [immediate-implant/infected-socket] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: 저자는 감염을 실패 위험인자로 결론짓지만 신뢰구간 하한이 1.04이고, 전 연구가 비무작위 2군 설계(불명확~높은 비뚤림 위험)이며, 감염 부위를 급성/만성·근관성/치주성으로 나누지 않고 합산했다 — 이후 더 큰 종합 연구들의 "생존율 차이 없음"과 상충한다.
  - ▸ 출발(`de-oliveira-neto-2019-immediate-dental-implants-placed-into`) 세줄: SR+MA (PROSPERO CRD42018092156; 2018년 5월까지 7개 DB; 사람 임상연구 8편·임플란트 935개; Cochrane 비뚤림 위험 전반 불명확, 참여자·시술자 눈가림은 전 연구 high risk)로, 항생제 투여·추적 1년 이상·전신질환 없는 환자만 포함해 감염 vs 비감염 발치와 즉시식립을 비교. 감염 부위의 임플란트 실패 위험비 2.99 (95% CI 1.04–8.56, p=0.04, I²=0%), 연구별 생존율 90.8–100%; 변연골 소실(MD −0.03 mm)

- `de-oliveira-neto-2019-immediate-dental-implants-placed-into` [immediate-implant/infected-socket] (HIGH-far→lee-2018-comparison-immediate-implant-placement-infected, '상충' · 상충)
  - **근거 문장**: 감염 소켓 즉시식립에 대해 위키가 보유한 SR+MA들([[immediate-implant/infected-socket/saijeva-2020-immediate-implant-placement-non-infected-sockets]] RR=0.99, [[immediate-implant/infected-socket/lee-2018-comparison-immediate-implant-placement-infected]] 생존 차이 NS, [[immediate-implant/infected-socket/pranckeviciene-2024-immediate-implant-periapical-pathology-sr-ma]])는 모두 "감염 여부로 생존율 차이 없음"인데, 이 2019 MA는 유일하게 통계적으로 유의한 
  - ▸ 출발(`de-oliveira-neto-2019-immediate-dental-implants-placed-into`) 세줄: SR+MA (PROSPERO CRD42018092156; 2018년 5월까지 7개 DB; 사람 임상연구 8편·임플란트 935개; Cochrane 비뚤림 위험 전반 불명확, 참여자·시술자 눈가림은 전 연구 high risk)로, 항생제 투여·추적 1년 이상·전신질환 없는 환자만 포함해 감염 vs 비감염 발치와 즉시식립을 비교. 감염 부위의 임플란트 실패 위험비 2.99 (95% CI 1.04–8.56, p=0.04, I²=0%), 연구별 생존율 90.8–100%; 변연골 소실(MD −0.03 mm)

- `cosola-2026-socket-shield-vs-conventional-immediate-implant-sr` [immediate-implant/socket-shield] (HIGH-far→lin-2022-socket-shield-technique-systematic-review-meta, 'overturn' · 결론 뒤집음)
  - **근거 문장**: Held SST syntheses ([[immediate-implant/socket-shield/lu-2025-socket-shield-conventional-aesthetic-meta]], [[immediate-implant/socket-shield/lin-2022-socket-shield-technique-systematic-review-meta]]) are pooled analyses; this 2026 J Prosthet Dent SR is a newer, independent qualitative synthesis of the same SST-vs-CIP question (surfaced by PubMed surveillance). Ingested abstract-only to record dire
  - ▸ 출발(`cosola-2026-socket-shield-vs-conventional-immediate-implant-sr`) 세줄: 질적 체계적 문헌고찰(PRISMA, 6개 데이터베이스, 2025년 7월까지, 메타분석 없음): 소켓실드 기법(Socket Shield Technique, SST) vs 기존 즉시식립(Conventional Immediate Placement, CIP)을 3개월 이상 추적한 비교 임상연구 11편(임플란트 423개) 대상, 초록 전용(원문 미확보). 초록 기준 두 군 모두 임플란트 생존율 95% 초과, SST는 협측·치조정 골소실이 "유의하게" 적고 핑크심미점수(Pink Esthetic Score, 

- `wang-2020-volumetric-facial-contour-changes-immediately` [immediate-implant/esthetic-soft-tissue] (HIGH-far→pitman-2022-immediate-implant-provisionalization-sr-ma, 'in contrast to' · 대조)
  - **근거 문장**: - [[immediate-implant/esthetic-soft-tissue/pitman-2022-immediate-implant-provisionalization-sr-ma]] — this paper's volumetric finding (provisionalization favors soft-tissue contour) is directionally consistent with Pitman's pooled finding of less midfacial recession with immediate provisionalization (papillae were unaffected there), in contrast to Chan 2019's own null finding on the identical coho
  - ▸ 출발(`wang-2020-volumetric-facial-contour-changes-immediately`) 세줄: 무작위대조시험 (Randomized Controlled Trial, RCT), 발치가 불가피한 상악 전치부·소구치에 즉시식립 (Immediate Implant Placement, IIP)된 단일임플란트 환자 n=40명 대상; 임시크라운을 이용한 즉시 임시보철 (Immediate Provisionalization)군과 치유지대주 (Healing Abutment)군의 12개월 3차원 안면 치조정 윤곽 변화를 비교. 선형 3차원 공간적 흡수 (Linear 3D Spatial Resorption)는 0.

- `saito-2018-flapless-postextraction-platform-switch-soft-tissue-thickness` [immediate-implant/esthetic-soft-tissue] (SOFT→linkevicius-2015-radiological-comparison-laser-microtextured-platform-switched, 'whereas' · 반면(대조))
  - **근거 문장**: - [[implants/mbl/linkevicius-2015-radiological-comparison-laser-microtextured-platform-switched]] — thin-mucosa (≤2 mm) posterior-mandible study where platform-switched and laser-microtextured implants both lost ~1.4 mm crestal bone at 1 year. No typed edge (judged 2026-12-15): not a conflict — that study has no non-PS comparator and measures bone, whereas this paper measures soft-tissue thickness
  - ▸ 출발(`saito-2018-flapless-postextraction-platform-switch-soft-tissue-thickness`) 세줄: 전향적 4군 임상연구(상악 전치부 단일치 56명, 무판막 발치·즉시식립·즉시 나사고정 임시수복, 2012–2016) — 비플랫폼스위칭 (non-platform-switched, Non-PS, n=14), Non-PS+협측 gap 골이식 (BG/Non-PS, n=14), 플랫폼스위칭 (platform switching, PS, n=15), PS+골이식 (BG/PS, n=13)을 비교했고, 최종 수복 12개월 후 석고모형 3D 스캔으로 협설 치조제 변화와 유리치은연 2 mm 하방 협측 중앙 연조직 두
  - ▸ 대상(`linkevicius-2015-radiological-comparison-laser-microtextured-platform-switched`) 세줄: 비교 임상연구(초록만 확보) — 얇은 점막(≤2 mm) 환자 30명에게 레이저 미세조직화(Laser-Microtextured) 4.6 mm 임플란트 30개와 플랫폼 스위칭(Platform Switching, PS) 5/4 mm 임플란트 30개를 식립하고 1년까지 방사선 추적. 부하 전 레이저 미세조직화군의 치조정골 소실이 유의하게 적었다 — 2개월 0.71 ± 0.25 mm vs 1.02 ± 0.25 mm(p = 0.001), 장착 시 1.10 ± 0.30 mm vs 1.37 ± 0.27 mm(p

- `huynh-ba-2010-analysis-socket-bone-wall` [immediate-implant/anatomic-assessment] (HIGH-far→huynh-ba-2018-immediate-loading-vs-early-conventional, 'contradict' · 반박·충돌)
  - **근거 문장**: - [[immediate-implant/loading-protocol/huynh-ba-2018-immediate-loading-vs-early-conventional]] — **Same first author, unrelated question.** Huynh-Ba's 2018 SR (PROSPERO #49604, 9 studies, no meta-analysis) asks a patient-reported-outcome question about *loading* timing for Type 1 single-tooth implants. It is a different study on a different axis, not a sibling report of the trial this page's measu
  - ▸ 출발(`huynh-ba-2010-analysis-socket-bone-wall`) 세줄: 횡단적 형태계측 연구 (n = 93 발치 부위, 상악 심미 영역 — 견치~견치 및 제2소수치; 진행 중인 전향적 무작위대조 다중임상시험 (Prospective Randomized-Controlled Multicenter Clinical Trial)의 일부, Clin Oral Implants Res 2010) — 발치 시점에 협측·구개측 치조 골벽 두께를 직접 계측. 협측 평균 1 mm vs 구개측 1.2 mm (P<0.05); 전방(견치~견치) 협측 평균 0.8 mm vs 구개부(제2소수치) 1.

- `harimkar-2025-zirconia-peek-marginal-fit-cad-cam` [prosthetic-materials] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: 1. **Synthesis resolving conflicting individual studies:** pooled 8 studies that individually showed contradictory results into a unified framework, demonstrating that the apparent contradiction (zirconia vs. PEEK superiority) depends heavily on methodology and processing conditions.
  - ▸ 출발(`harimkar-2025-zirconia-peek-marginal-fit-cad-cam`) 세줄: CAD/CAM 지르코니아(Zirconia)·PEEK 코핑(coping) 변연적합도 (marginal fit)를 비교한 체외 연구 8편의 SR+MA. 지르코니아는 8편 중 6편에서 수치상 우수(17–60 µm 범위), PEEK는 밀링 가공 형태가 프레스·과립형 대비 일관되게 양호. 5편 메타분석(n=126)의 표준화 평균차 (SMD)=1.72 µm, p=0.12로 유의하지 않았고 I²=95%의 극심한 이질성 존재; 양재료 모두 임상적 허용 기준(<120 µm) 충족.

- `harimkar-2025-zirconia-peek-marginal-fit-cad-cam` [prosthetic-materials] (HIGH-no-target, 'conflicting result' · 상충 결과)
  - **근거 문장**: Systematic review and meta-analysis directly comparing marginal fit of zirconia vs. PEEK copings fabricated by CAD/CAM — provides synthesized in-vitro evidence on a clinically important outcome (marginal adaptation) for two materials increasingly used in fixed prosthodontics. Fills a gap where individual studies gave conflicting results.
  - ▸ 출발(`harimkar-2025-zirconia-peek-marginal-fit-cad-cam`) 세줄: CAD/CAM 지르코니아(Zirconia)·PEEK 코핑(coping) 변연적합도 (marginal fit)를 비교한 체외 연구 8편의 SR+MA. 지르코니아는 8편 중 6편에서 수치상 우수(17–60 µm 범위), PEEK는 밀링 가공 형태가 프레스·과립형 대비 일관되게 양호. 5편 메타분석(n=126)의 표준화 평균차 (SMD)=1.72 µm, p=0.12로 유의하지 않았고 I²=95%의 극심한 이질성 존재; 양재료 모두 임상적 허용 기준(<120 µm) 충족.

- `lorusso-2025-tightening-torques-cone-morse-fatigue` [prosthetic-materials/abutment-screw] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: > Absolute microgap values (micrometers) are only in figures and were not in the retrieved text. The paper has internal inconsistencies: implant diameter 3.5 vs 3.8 mm, 1 x 10^4 loads vs a 1,000,000-cycle limit, a different test frequency for the 25 Ncm group (3 Hz vs 15 Hz), a mislabelled 40 Ncm paragraph, and a Discussion sentence about a "significant reduction" in microgap that contradicts the 
  - ▸ 출발(`lorusso-2025-tightening-torques-cone-morse-fatigue`) 세줄: 6° 콘 모스(cone morse) 내부 육각 연결 임플란트 80개(그룹당 10개; 토크 4수준 x 하중군/비하중 대조군)를 30°로 매립해 25·30·35·40 Ncm로 체결한 뒤, 종단면에서 주사전자현미경(SEM)·디지털 현미경으로 임플란트-어버트먼트 미세간극(microgap)을 측정한 in vitro 피로시험. 네 조건 모두에서 토크군 간 미세간극 차이가 유의했고(Kruskal-Wallis p=0.0121 하중 굴곡, 0.0027 하중 신전, 0.0337 대조 굴곡, 0.0021 대조 신전)

- `chen-2025-lasers-vs-topical-desensitizing-agents-dentin-hypersensitivity-sr-ma` [dentin-hypersensitivity] (SOFT→shan-2021-low-level-light-therapy-dentin-hypersensitivity-sr-ma, 'whereas' · 반면(대조))
  - **근거 문장**: - [[dentin-hypersensitivity/shan-2021-low-level-light-therapy-dentin-hypersensitivity-sr-ma]] — LLLT vs placebo/other desensitizers; fluoride was the one comparator LLLT beat, whereas here lasers beat topical agents only at long-term air blast.
  - ▸ 출발(`chen-2025-lasers-vs-topical-desensitizing-agents-dentin-hypersensitivity-sr-ma`) 세줄: SR+MA(PRISMA, 6개 DB, RCT만, 모든 하위군 I² > 50%로 랜덤효과모형): 상아질 과민증에서 레이저 vs 국소 탈감작제 비교 (초록만 확보). 레이저는 장기 공기분사 하위군에서만 우월했고 나머지는 차이 없음; 일부 하위군은 민감도 분석에서 불안정, 중기 촉각 군은 출판 편향, GRADE 확실성 매우 낮음. 레이저 우위를 단정할 근거는 불충분하며 레이저는 실행 가능한 선택지일 뿐 직접비교 우월성은 확립되지 않음.
  - ▸ 대상(`shan-2021-low-level-light-therapy-dentin-hypersensitivity-sr-ma`) 세줄: SR+MA(35편·RCT 20편, 2020.12까지): LLLT/광생체조절이 즉시·중간·지속 시간대에서 위약 및 타 탈감작제와 비교. LLLT는 위약 대비 세 시간대 모두 유의하게 우수(SMD 1.09→1.32→2.86); 불소 제제 제외 타 탈감작제 대비 우월성 없음(I²=64–95%). LLLT는 DH에 효과적이며 장기 추적에서 불화물 능가, 그러나 타 제제와 동등 — 높은 이질성·낮은 근거 질로 표준 프로토콜 미확립.

- `tmj-dislocation-acute-reduction-overview` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: Nothing in this chain is a contradiction of fact. The consensus did not find contrary data; it declined to recommend a technique its voters could not perform. That is a legitimate guideline decision — a recommendation to use an unfamiliar manoeuvre in an emergency is a recommendation to fail at it — but it has a clear corollary for the wiki: **the technique with the best randomized support is the 
  - ▸ 출발(`tmj-dislocation-acute-reduction-overview`) 세줄: 이 하위 종합은 모체 TMJ 탈구 종합의 Axis 1, 급성 정복을 담는다. 손목 피벗 술기가 무작위 근거에서 첫 시도 성공률이 가장 높고(97%), 구강외 경로는 약한 술기가 아니라 편측에 특이적이며, 환자 유도 정복은 두 독립 비통제 시리즈가 지지하는 구제 옵션이다. 지연되거나 아팠던 실패 시도 뒤에는 성공률이 떨어지므로, 일반 정복이 실패하면 같은 술기를 반복하지 말고 패러다임을 바꾼다.

- `implant-placement-protocol-submerged-one-stage-one-piece-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: > - 상충 지점: 같은 축에서 MBL 방향이 문헌마다 다름 — Moustafa Ali·Troiano(SR+MA)·Aal 2025는 비침습식 수치상 유리, Verma 2024(3개월 RCT)는 **침습식 0.18 vs 해부형 치유지대주 0.34 mm(p<0.001)로 침습식 유리**(심미형 좁은 기저 치유지대주 0.21 mm는 침습식과 비유의), Flores-Guillén 2017(5년)도 침습식 수치상 유리. 전체 차이 0.12–0.19 mm로 임상 의의 미만 — 단정 금지. (이전 판의 Verma 방향 기재 오류 정정)
  - ▸ 출발(`implant-placement-protocol-submerged-one-stage-one-piece-overview`) 세줄: 24편(SR+MA 5[우산리뷰 1 포함], SR 3, RCT 10, 전향 코호트 1, 후향 코호트 1, 동물 2, in-vitro·컴퓨터 모델 2) 종합: 생존율에서는 모든 비교(침습식 vs 비침습식, 1단계 vs 2단계, 원-피스 vs 투-피스)가 비유의이며(예외: Troiano 2018은 비침습식 조기 실패 +2%, Giok 2026 우산리뷰가 이 축을 고확실성 실패 인자로 등급화 — 방향 미기재·Troiano 재평가 가능성) 대부분 검정력 부족이라 동등성의 증거가 아니다; 신규 RCT(Pra

- `smoking-tobacco-periodontal-implant-overview` [overviews] (HIGH-no-target, 'Conflicting Evidence' · 상충 결과)
  - **근거 문장**: ## Early Failure — Conflicting Evidence (updated 2026-12-23)
  - ▸ 출발(`smoking-tobacco-periodontal-implant-overview`) 세줄: 흡연·담배제품과 치주/임플란트/발치 위험에 관한 보유 논문 23편 종합(2026-12-23 갱신): 기전·미생물(Apatzidou 2022, Chih 2023, Shibli 2024) → 생존/골소실·임플란트주위염 발생(Mustapha 2022, Fan 2024, Calciolari 2026, Reis 2023) → 제품별 MBL 순위(Vámos 2024, Bangiev 2025) → 용량-반응(Naseri 2020) → 과거흡연자(Kim 2026; Caggiano 2022는 임플란트 자료 없음)

- `open-healing-arp-technique-variables-overview` [overviews] (HIGH-no-target, '대비되는' · 대비)
  - **근거 문장**: 같은 맥락에서 Friedmann 2026(전향 증례시리즈, 49명 62부위)은 완전 흡수형 재료(SCLC/HA: 당 가교 콜라겐/수산화인회석 스펀지)로 개방치유(봉합만, 막·판막 없음)를 수행해 전 부위 합병증 없이 치유, 72% 추가 증대 불필요, 6개월 이후 재진입에서 이종골 완전 개조(잔여 이종골 0)를 확인했다. 협측골 ≥50% 잔존이 적응증이며, 대조군 없는 증례시리즈로 비교 결론은 불가하나, Benekou의 pooled 잔존 20.49%와 대비되는 **완전흡수 재료의 open-healing 적용 가능성**을 처음 제시한다. [미검증 — 증례시리즈]
  - ▸ 출발(`open-healing-arp-technique-variables-overview`) 세줄: Open-healing(개방치유) 치조제 보존술(Alveolar Ridge Preservation, ARP) 술기 변수 종합: 판막거상 vs 무판막은 골 폭·높이가 동등(Lee 2018 SR+MA, NS)하나 각화치은폭(Keratinized Gingiva Width, KGW)은 판막거상에서 −3.21 mm 더 소실(p<0.00001) → 무판막/개방치유 우선; hidden X suture가 기존 X suture보다 협측 KT 보존 우수(+0.25 vs −1.56 mm, Park 2016 RCT),

- `apical-patency-endodontic-outcome-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: > - **술후 통증과의 관계**: "개통성이 통증을 악화시킨다"는 전통적 우려는 최신 메타분석에서 지지되지 않음 — 오히려 통증 완화 가능성이 시사되나 개별 연구 간 상충.
  - ▸ 출발(`apical-patency-endodontic-outcome-overview`) 세줄: 두 전용 연구가 근단 개통성 (Apical Patency, AP) 임상 근거를 종합한다: Kuzhanchinathan 2024 SR(5편 임상연구, 4370근관; PROSPERO CRD42022374966)에서 AP 유지가 장기 치유율 **2배** 증가와 연관됐고, Ishizaki 2026 종합 리뷰는 "해부학적 개통성 vs 시술적 개통성" 개념 구분을 제시하며 AP와 술후 통증·해부학과의 관계를 종합했다. Ishizaki 2026이 인용한 최신 메타분석들은 AP가 술후 통증을 악화보다 오히려 완

- `apical-patency-endodontic-outcome-overview` [overviews] (HIGH-no-target, 'contrary to' · 상반된 결과)
  - **근거 문장**: Recent meta-analyses cited by Ishizaki 2026 suggest AP may *alleviate* rather than exacerbate postoperative pain — contrary to decades of clinical anxiety — but the evidence across individual studies remains conflicting; the evidence base for AP and healing is thin (only 1 RCT among 5 studies) and heterogeneous, precluding meta-analysis.
  - ▸ 출발(`apical-patency-endodontic-outcome-overview`) 세줄: 두 전용 연구가 근단 개통성 (Apical Patency, AP) 임상 근거를 종합한다: Kuzhanchinathan 2024 SR(5편 임상연구, 4370근관; PROSPERO CRD42022374966)에서 AP 유지가 장기 치유율 **2배** 증가와 연관됐고, Ishizaki 2026 종합 리뷰는 "해부학적 개통성 vs 시술적 개통성" 개념 구분을 제시하며 AP와 술후 통증·해부학과의 관계를 종합했다. Ishizaki 2026이 인용한 최신 메타분석들은 AP가 술후 통증을 악화보다 오히려 완

- `apical-patency-endodontic-outcome-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: Ishizaki 2026이 인용한 최신 메타분석들은 AP가 술후 통증을 악화보다 오히려 완화할 수 있다고 시사하지만 개별 연구 간 상충이 지속되며, 치유 근거 기반도 취약하다(RCT 1편·전향 임상연구 4편, 이질적 설계 → 메타분석 불가).
  - ▸ 출발(`apical-patency-endodontic-outcome-overview`) 세줄: 두 전용 연구가 근단 개통성 (Apical Patency, AP) 임상 근거를 종합한다: Kuzhanchinathan 2024 SR(5편 임상연구, 4370근관; PROSPERO CRD42022374966)에서 AP 유지가 장기 치유율 **2배** 증가와 연관됐고, Ishizaki 2026 종합 리뷰는 "해부학적 개통성 vs 시술적 개통성" 개념 구분을 제시하며 AP와 술후 통증·해부학과의 관계를 종합했다. Ishizaki 2026이 인용한 최신 메타분석들은 AP가 술후 통증을 악화보다 오히려 완

- `alcohol-extraction-implant-surgery-risk-overview` [overviews] (HIGH-no-target, '뒤집' · 뒤집음)
  - **근거 문장**: > - **결론 7 — 감염 합병증에서는 음주가 유의하다.** 악골 골수염 54명에서 음주 습관은 합병증군의 41.2%, 비합병증군의 10.8%에서 확인됐다 (p=0.025). 뒤집어 계산하면 주요 합병증은 음주자 7/11(63.6%) vs 비음주자 10/43(23.3%)이다. 단 흡연(p=0.018)·영양실조(p=0.027)와 같은 표 안에 있고 다변수 보정이 없어 **세 변수를 한 덩어리("숙주 예비력")로 읽어야 한다**.
  - ▸ 출발(`alcohol-extraction-implant-surgery-risk-overview`) 세줄: 보유 10편(메타분석·SR 3, 후향 코호트 3, 동물실험 2, 논평 1, 반대 코호트 1)으로 "음주가 발치·임플란트 수술에서 무엇을 바꾸는가"를 종합. 일관된 결론은 **"음주 여부"가 아니라 "용량"**이 신호라는 것 — 과량 음주는 임플란트 실패 (교차비 (Odds Ratio, OR) 2.78, 95% 신뢰구간 (Confidence Interval, CI) 2.08–3.91)와 임플란트 주위염(OR 2.07, 1.49–2.85)을 올리지만 전체 음주군은 중립(OR 0.87)이고, 간경변 출

- `alcohol-extraction-implant-surgery-risk-overview` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: Synthesis of 10 held papers answering what alcohol changes about tooth extraction and implant surgery: three meta-analyses / systematic reviews, three retrospective cohorts, two animal experiments, one review-commentary, and one contradicting cohort.
  - ▸ 출발(`alcohol-extraction-implant-surgery-risk-overview`) 세줄: 보유 10편(메타분석·SR 3, 후향 코호트 3, 동물실험 2, 논평 1, 반대 코호트 1)으로 "음주가 발치·임플란트 수술에서 무엇을 바꾸는가"를 종합. 일관된 결론은 **"음주 여부"가 아니라 "용량"**이 신호라는 것 — 과량 음주는 임플란트 실패 (교차비 (Odds Ratio, OR) 2.78, 95% 신뢰구간 (Confidence Interval, CI) 2.08–3.91)와 임플란트 주위염(OR 2.07, 1.49–2.85)을 올리지만 전체 음주군은 중립(OR 0.87)이고, 간경변 출

- `tmj-pharmacological-intraarticular-treatment-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: | 통증 (VAS) | **상충**: Zhu 위약보다 우수, Saini 1·3·6개월 비유의 | 근막통증 (Zhu) | 미보고 (Saini) | Saini 통합은 4편뿐 |
  - ▸ 출발(`tmj-pharmacological-intraarticular-treatment-overview`) 세줄: 근육형 vs 관절내형 분류가 약물 선택의 전제: 근육형엔 BTX-A(근막통, 저~중등 GRADE)·시클로벤자프린(SBU NMA 최고순위, 단기), 관절내형엔 HA±MESNA 관절강세척(원판 변위), 글루코사민+HA(골관절염 장기), i-PRF(TSA 확인, MD −1.62 VAS) — 14편 종합; 2026-12-16 갱신: 관절강세척 단독 우월성 미입증(Valenzuela-Fuenzalida 2026), BoNT-A 불응 환자 한정(De Santana 2026), PBMT 단기 보조로 하향(Wu

- `tmj-pharmacological-intraarticular-treatment-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: **[2026-12-23] 두 메타분석의 상충은 대부분 해석 차이다**: Saini가 통증에 통합한 4편 중 3편이 Zhu의 6편에도 들어 있고, 1개월 추정치는 −1.71 vs −1.78로 거의 같다. Saini는 0을 포함하지 않는 신뢰구간을 비유의로 서술했다. 실제 차이는 6개월(−1.33 vs −2.07)에 있다. 서로 독립된 찬반 근거가 아니라 작고 이질적인 하나의 근거로 읽는다. [확인]
  - ▸ 출발(`tmj-pharmacological-intraarticular-treatment-overview`) 세줄: 근육형 vs 관절내형 분류가 약물 선택의 전제: 근육형엔 BTX-A(근막통, 저~중등 GRADE)·시클로벤자프린(SBU NMA 최고순위, 단기), 관절내형엔 HA±MESNA 관절강세척(원판 변위), 글루코사민+HA(골관절염 장기), i-PRF(TSA 확인, MD −1.62 VAS) — 14편 종합; 2026-12-16 갱신: 관절강세척 단독 우월성 미입증(Valenzuela-Fuenzalida 2026), BoNT-A 불응 환자 한정(De Santana 2026), PBMT 단기 보조로 하향(Wu

- `tmj-pharmacological-intraarticular-treatment-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: | Zhu 2020 | SR+MA | 20 RCT | 낮음 | BTX-A (실제 출판 2024; Saini 2024와 결론 상충) |
  - ▸ 출발(`tmj-pharmacological-intraarticular-treatment-overview`) 세줄: 근육형 vs 관절내형 분류가 약물 선택의 전제: 근육형엔 BTX-A(근막통, 저~중등 GRADE)·시클로벤자프린(SBU NMA 최고순위, 단기), 관절내형엔 HA±MESNA 관절강세척(원판 변위), 글루코사민+HA(골관절염 장기), i-PRF(TSA 확인, MD −1.62 VAS) — 14편 종합; 2026-12-16 갱신: 관절강세척 단독 우월성 미입증(Valenzuela-Fuenzalida 2026), BoNT-A 불응 환자 한정(De Santana 2026), PBMT 단기 보조로 하향(Wu

- `peri-implantitis-treatment-modalities-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: > - **국소 미노사이클린 연고 (Minocycline Ointment) 2편 추가(2026-11-25, 미노클린 계열 근거 수집)**: ① **Park 2021** (4기관 3군 RCT, 114명, 12주, 초록만): 변연청결 + 메트로니다졸·미노사이클린 연고 31.6%, 미노사이클린 연고 단독 20.5%, 변연청결 단독 2.7% 치료성공(p=0.011/0.040) — Lee 2026 미노사이클린 RCT와 같은 방향. 병용의 추가 이득은 PPD ≥8 mm 깊은 포켓에서만. 다만 최선의 군에서도 약 2/3가 미해소. Park은 Liu 2026·Grusovin 2022 메타분석에 **이미 포함**된 시험이라 독립 근거로 이중 계산하면 안 된다. ② **Shibli 2026** (네트워크 메타분석 (NMA),
  - ▸ 출발(`peri-implantitis-treatment-modalities-overview`) 세줄: 이 하위 종합은 모체 임플란트주위염 종합의 점막염 예방, 비수술 보조 요법, 수술 표면 오염 제거, 임플란트플라스티, 재건, 전신 항생제·장기 내구성 절을 담는다. 점막염에서는 기계적 제거가 중심이고(RCT 1편에서 구강위생교육만으로 36–39%가 해소됐고 전문가 기구치료가 더 보탰다) 약제·기구 보조제는 일관된 이득이 없으며, 우월한 수술 오염 제거 프로토콜은 없고, 티타늄 브러시는 임플란트플라스티에 뒤지지 않으며, 실제 진료의 1년 성공률은 프로토콜과 무관하게 약 55%다. 재건과 연조직 보조

- `peri-implantitis-treatment-modalities-overview` [overviews] (SOFT→keratinized-mucosa-peri-implant-health-overview, 'unlike' · 다름)
  - **근거 문장**: - This is a surgical phenotype adjunct, unlike the chemical adjuncts above that add nothing consistent. Quasi-random allocation and an abstract-only reading keep it hypothesis-level; see [[overviews/keratinized-mucosa-peri-implant-health-overview]]. [quasi-rct, abstract-only]
  - ▸ 출발(`peri-implantitis-treatment-modalities-overview`) 세줄: 이 하위 종합은 모체 임플란트주위염 종합의 점막염 예방, 비수술 보조 요법, 수술 표면 오염 제거, 임플란트플라스티, 재건, 전신 항생제·장기 내구성 절을 담는다. 점막염에서는 기계적 제거가 중심이고(RCT 1편에서 구강위생교육만으로 36–39%가 해소됐고 전문가 기구치료가 더 보탰다) 약제·기구 보조제는 일관된 이득이 없으며, 우월한 수술 오염 제거 프로토콜은 없고, 티타늄 브러시는 임플란트플라스티에 뒤지지 않으며, 실제 진료의 1년 성공률은 프로토콜과 무관하게 약 55%다. 재건과 연조직 보조
  - ▸ 대상(`keratinized-mucosa-peri-implant-health-overview`) 세줄: 24편 종합(우산 2, SR+MA 3, 전향 1, 전문가합의 2, SR 1, 서술고찰 1): 각화점막 폭(KMW) ≥2 mm 역치는 모든 근거 등급에서 수렴; 연조직 대리지표(치태 TSA-확정 MD 0.37[Ravidà 2022]·eOR 5.34, 염증 eOR 3.13, 퇴축 eOR 4.05[Sabri 2025])에는 연관성이 강하고 일관적; 임플란트주위염·MBL 연관성은 방향성 존재하나 TSA상 검정력 부족(I²=80–97%). Roccuzzo 2025 전향 코호트(20년, n=64, 하악 구치

- `peri-implantitis-treatment-modalities-overview` [overviews] (HIGH-no-target, 'Contradict' · 반박·충돌)
  - **근거 문장**: - **Contradicted on the bone outcome (2026).** Liu 2026 (SR+MA, 22 RCTs) found no bone-level benefit of adjunctive antibiotics (WMD 0.03 mm, P=0.39), against Bai's SA+MD top rank for MBL. The likely reasons and what remains undetermined are set out under "Liu 2026 vs Bai 2024" in the antibiotic section below.
  - ▸ 출발(`peri-implantitis-treatment-modalities-overview`) 세줄: 이 하위 종합은 모체 임플란트주위염 종합의 점막염 예방, 비수술 보조 요법, 수술 표면 오염 제거, 임플란트플라스티, 재건, 전신 항생제·장기 내구성 절을 담는다. 점막염에서는 기계적 제거가 중심이고(RCT 1편에서 구강위생교육만으로 36–39%가 해소됐고 전문가 기구치료가 더 보탰다) 약제·기구 보조제는 일관된 이득이 없으며, 우월한 수술 오염 제거 프로토콜은 없고, 티타늄 브러시는 임플란트플라스티에 뒤지지 않으며, 실제 진료의 1년 성공률은 프로토콜과 무관하게 약 55%다. 재건과 연조직 보조

- `peri-implantitis-treatment-modalities-overview` [overviews] (HIGH-no-target, 'refut' · 반증)
  - **근거 문장**: - Jervoe-Storm 2024 (Cochrane SR, 50 RCTs): **included no peri-implantitis study** and one very small mucositis study without 6-month data, so it neither supports nor refutes aPDT here. In periodontitis the evidence was very low certainty with no clinically important benefit. Corrected 2026-12-24 after full-text comparison [확인]
  - ▸ 출발(`peri-implantitis-treatment-modalities-overview`) 세줄: 이 하위 종합은 모체 임플란트주위염 종합의 점막염 예방, 비수술 보조 요법, 수술 표면 오염 제거, 임플란트플라스티, 재건, 전신 항생제·장기 내구성 절을 담는다. 점막염에서는 기계적 제거가 중심이고(RCT 1편에서 구강위생교육만으로 36–39%가 해소됐고 전문가 기구치료가 더 보탰다) 약제·기구 보조제는 일관된 이득이 없으며, 우월한 수술 오염 제거 프로토콜은 없고, 티타늄 브러시는 임플란트플라스티에 뒤지지 않으며, 실제 진료의 1년 성공률은 프로토콜과 무관하게 약 55%다. 재건과 연조직 보조

- `peri-implantitis-treatment-modalities-overview` [overviews] (HIGH-far→ramanauskaite-2026-factors-influencing-effectiveness-surgical-therapy, 'conflicting evidence' · 상충 결과)
  - **근거 문장**: - **Graft type and inflammation — conflicting evidence.** Meta-analytic evidence cited by Su favors **xenogenic bone substitutes over autogenous bone or non-GBR treatment** for inflammation reduction and radiographic bone gain. The graft-type and radiographic part agrees with the Ramanauskaite 2026 narrative review ([[implants/peri-implantitis/ramanauskaite-2026-factors-influencing-effectiveness-s
  - ▸ 출발(`peri-implantitis-treatment-modalities-overview`) 세줄: 이 하위 종합은 모체 임플란트주위염 종합의 점막염 예방, 비수술 보조 요법, 수술 표면 오염 제거, 임플란트플라스티, 재건, 전신 항생제·장기 내구성 절을 담는다. 점막염에서는 기계적 제거가 중심이고(RCT 1편에서 구강위생교육만으로 36–39%가 해소됐고 전문가 기구치료가 더 보탰다) 약제·기구 보조제는 일관된 이득이 없으며, 우월한 수술 오염 제거 프로토콜은 없고, 티타늄 브러시는 임플란트플라스티에 뒤지지 않으며, 실제 진료의 1년 성공률은 프로토콜과 무관하게 약 55%다. 재건과 연조직 보조

- `peri-implantitis-treatment-modalities-overview` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: ### Do the meta-analyses agree on bone? Liu 2026 vs Bai 2024 (contradiction)
  - ▸ 출발(`peri-implantitis-treatment-modalities-overview`) 세줄: 이 하위 종합은 모체 임플란트주위염 종합의 점막염 예방, 비수술 보조 요법, 수술 표면 오염 제거, 임플란트플라스티, 재건, 전신 항생제·장기 내구성 절을 담는다. 점막염에서는 기계적 제거가 중심이고(RCT 1편에서 구강위생교육만으로 36–39%가 해소됐고 전문가 기구치료가 더 보탰다) 약제·기구 보조제는 일관된 이득이 없으며, 우월한 수술 오염 제거 프로토콜은 없고, 티타늄 브러시는 임플란트플라스티에 뒤지지 않으며, 실제 진료의 1년 성공률은 프로토콜과 무관하게 약 55%다. 재건과 연조직 보조

- `peri-implantitis-treatment-modalities-overview` [overviews] (HIGH-far→bai-2024-seven-nonsurgical-methods-peri-implantitis-network, 'contradict' · 반박·충돌)
  - **근거 문장**: [[implants/peri-implantitis/liu-2026-efficacy-of-adjunctive-antibiotics-compared]] (SR+MA, 22 RCTs, 1028 patients, search to January 2026) found no bone-level benefit of adjunctive antibiotics (WMD 0.03 mm, 95% CI −0.04 to 0.11, P=0.39, 7 trials, I²=0%), alongside small soft-tissue gains (PPD −0.69 mm, CAL −0.55 mm, BOP −12.45 percentage points; I² 91–95%) and similar PPD gains by route (local −0.
  - ▸ 출발(`peri-implantitis-treatment-modalities-overview`) 세줄: 이 하위 종합은 모체 임플란트주위염 종합의 점막염 예방, 비수술 보조 요법, 수술 표면 오염 제거, 임플란트플라스티, 재건, 전신 항생제·장기 내구성 절을 담는다. 점막염에서는 기계적 제거가 중심이고(RCT 1편에서 구강위생교육만으로 36–39%가 해소됐고 전문가 기구치료가 더 보탰다) 약제·기구 보조제는 일관된 이득이 없으며, 우월한 수술 오염 제거 프로토콜은 없고, 티타늄 브러시는 임플란트플라스티에 뒤지지 않으며, 실제 진료의 1년 성공률은 프로토콜과 무관하게 약 55%다. 재건과 연조직 보조

- `peri-implantitis-treatment-modalities-overview` [overviews] (AMBIG→liu-2026-efficacy-of-adjunctive-antibiotics-compared, 'contradict' · 반박·충돌)
  - **근거 문장**: [[implants/peri-implantitis/liu-2026-efficacy-of-adjunctive-antibiotics-compared]] (SR+MA, 22 RCTs, 1028 patients, search to January 2026) found no bone-level benefit of adjunctive antibiotics (WMD 0.03 mm, 95% CI −0.04 to 0.11, P=0.39, 7 trials, I²=0%), alongside small soft-tissue gains (PPD −0.69 mm, CAL −0.55 mm, BOP −12.45 percentage points; I² 91–95%) and similar PPD gains by route (local −0.
  - ▸ 출발(`peri-implantitis-treatment-modalities-overview`) 세줄: 이 하위 종합은 모체 임플란트주위염 종합의 점막염 예방, 비수술 보조 요법, 수술 표면 오염 제거, 임플란트플라스티, 재건, 전신 항생제·장기 내구성 절을 담는다. 점막염에서는 기계적 제거가 중심이고(RCT 1편에서 구강위생교육만으로 36–39%가 해소됐고 전문가 기구치료가 더 보탰다) 약제·기구 보조제는 일관된 이득이 없으며, 우월한 수술 오염 제거 프로토콜은 없고, 티타늄 브러시는 임플란트플라스티에 뒤지지 않으며, 실제 진료의 1년 성공률은 프로토콜과 무관하게 약 55%다. 재건과 연조직 보조

- `peri-implantitis-treatment-modalities-overview` [overviews] (HIGH-far→shibli-2026-systemic-and-local-antibiotics-in, 'contradict' · 반박·충돌)
  - **근거 문장**: **A third meta-analysis sides with Bai — Shibli 2026 (abstract-only).** [[implants/peri-implantitis/shibli-2026-systemic-and-local-antibiotics-in]] (pairwise + network MA, 21 studies, 1,718 implants, search to March 2026, surgical and non-surgical) ranked systemic metronidazole + amoxicillin first for PPD and MBL (especially with surgery), metronidazole alone first in non-surgical treatment, and a
  - ▸ 출발(`peri-implantitis-treatment-modalities-overview`) 세줄: 이 하위 종합은 모체 임플란트주위염 종합의 점막염 예방, 비수술 보조 요법, 수술 표면 오염 제거, 임플란트플라스티, 재건, 전신 항생제·장기 내구성 절을 담는다. 점막염에서는 기계적 제거가 중심이고(RCT 1편에서 구강위생교육만으로 36–39%가 해소됐고 전문가 기구치료가 더 보탰다) 약제·기구 보조제는 일관된 이득이 없으며, 우월한 수술 오염 제거 프로토콜은 없고, 티타늄 브러시는 임플란트플라스티에 뒤지지 않으며, 실제 진료의 1년 성공률은 프로토콜과 무관하게 약 55%다. 재건과 연조직 보조

- `peri-implantitis-treatment-modalities-overview` [overviews] (AMBIG→grusovin-2022-antibiotics-non-surgical-peri-implantitis-ma, 'contradict' · 반박·충돌)
  - **근거 문장**: **A third meta-analysis sides with Bai — Shibli 2026 (abstract-only).** [[implants/peri-implantitis/shibli-2026-systemic-and-local-antibiotics-in]] (pairwise + network MA, 21 studies, 1,718 implants, search to March 2026, surgical and non-surgical) ranked systemic metronidazole + amoxicillin first for PPD and MBL (especially with surgery), metronidazole alone first in non-surgical treatment, and a
  - ▸ 출발(`peri-implantitis-treatment-modalities-overview`) 세줄: 이 하위 종합은 모체 임플란트주위염 종합의 점막염 예방, 비수술 보조 요법, 수술 표면 오염 제거, 임플란트플라스티, 재건, 전신 항생제·장기 내구성 절을 담는다. 점막염에서는 기계적 제거가 중심이고(RCT 1편에서 구강위생교육만으로 36–39%가 해소됐고 전문가 기구치료가 더 보탰다) 약제·기구 보조제는 일관된 이득이 없으며, 우월한 수술 오염 제거 프로토콜은 없고, 티타늄 브러시는 임플란트플라스티에 뒤지지 않으며, 실제 진료의 1년 성공률은 프로토콜과 무관하게 약 55%다. 재건과 연조직 보조

- `nsaid-aspirin-antiplatelet-interaction-overview` [overviews] (SOFT→romano-2025-nsaid-hypersensitivity-classification-diagnosis-wao, 'whereas' · 반면(대조))
  - **근거 문장**: - [[drug/analgesics/romano-2025-nsaid-hypersensitivity-classification-diagnosis-wao]] [consensus] — World Allergy Organization statement: cross-reactive reactions follow COX-1 inhibition, whereas drug-specific reactions do not. A different axis from platelet inhibition, but it decides whether a selective COX-2 inhibitor is a safe substitute.
  - ▸ 출발(`nsaid-aspirin-antiplatelet-interaction-overview`) 세줄: 6편(건강인 약력학 RCT 1편, OA+IHD 환자 RCT 1편, 9종 NSAID 인비트로 스크린 1편, 피라졸리논 인비트로 1편, 아스피린 State-of-the-Art 종설 1편, 셀레콕시브 안전성 umbrella SR+MA 1편) 종합: 특정 NSAID는 혈소판 COX-1 소수성 통로를 경쟁적으로 점유해 아스피린의 비가역적 Ser-529/530 아세틸화를 차단함으로써 항혈소판 효과를 소실시킨다. 이 상호작용은 복용 순서 의존적 — 아스피린 먼저(NSAID 2시간 전)면 NSAID가 하루 1회
  - ▸ 대상(`romano-2025-nsaid-hypersensitivity-classification-diagnosis-wao`) 세줄: 세계알레르기기구 (World Allergy Organization, WAO) 합의 성명서 (2025): 비스테로이드성 소염진통제 (Non-Steroidal Anti-Inflammatory Drugs, NSAIDs) 과민반응의 분류와 일상 진단 갱신. 반응을 COX-1 억제 기반 교차반응형 표현형 (N-ERD, NECD, NIUAA — 기존 NIUA를 대체하는 새 포괄 용어 — 및 혼합형), 약물특이 면역학적 표현형 (SNIUAA IgE 매개, SNIDHR T세포 매개), 새로 추가된 NSAID-음

- `intraoral-scanner-vs-conventional-impression-accuracy-overview` [overviews] (HIGH-no-target, 'Contradict' · 반박·충돌)
  - **근거 문장**: ## 7. Contradictions and caveats
  - ▸ 출발(`intraoral-scanner-vs-conventional-impression-accuracy-overview`) 세줄: 한 연구 그룹이 같은 계열의 3D 중첩 방법으로 13년간 전통 인상과 구강스캐너 (IOS) 정확도를 잰 5편(Ender 2013·2016×2·2019·2026)을 중심으로, 임플란트 인상 SR 1편, 임플란트 인상 모형 연구 1편, 맥락 논문 2편을 더한 9편 종합. 전통 탄성 인상재 전악 정밀도는 내내 10.6–21 µm였고 IOS는 격차를 일부만 좁혔다: 사분악은 2016년에 이미 동등 (전통 18.8 vs 최우수 IOS 21.7 µm, 3중 트레이 58.5 µm는 대부분의 스캐너보다 나쁨),

- `drug-analgesics-postop-pain-overview` [overviews] (HIGH-no-target, '대비되는' · 대비)
  - **근거 문장**: > - 단, **술전 corticosteroid는 매복 제3대구치에서 유효 신호** — 술전 dexamethasone 4mg 근육주사 1회가 위약 대비 통증·개구량·부종 모두 개선(Tamgadge 2025 split-mouth 비무작위 위약대조, n=60, day7 VAS 0.4 vs 1.6 p<0.001). NSAID-preemptive 무효(Costa)와 대비되는, 제3대구치 술전 약제의 핵심 옵션.
  - ▸ 출발(`drug-analgesics-postop-pain-overview`) 세줄: 치과 급성 통증 47편(SR+MA·Network MA 19·SR 3·RCT 6·후향 3·narrative 10·지침·합의 6) 통합: **2024 ADA 공식 CPG**(Carrasco-Labra 2024)가 최초 체계적 지침 — 전 시나리오 비오피오이드 1선(NSAID 단독 또는 + APAP 500mg); 단순 발치는 오피오이드 반대 권고, 외과 발치는 불충분 시에만 오피오이드 2선; 코르티코스테로이드 진통 보조는 반대 권고(통증 감소가 무의미 임계치 미만, Miroshnychenko 2023 

- `megagen-thread-depth-standard-vs-deep-overview` [overviews] (HIGH-no-target, '뒤집' · 뒤집음)
  - **근거 문장**: > - **맥락이 결과를 뒤집는다**: 즉시 발치와·가이드·하악 대구치에서는 deep이 각도 불이익이 컸지만, 골질이 나쁜 저밀도 부위에서는 deep/multi-thread가 ISQ를 보강할 수 있다. 같은 '깊은 나사산'이 부위에 따라 약이 될 수도, 독이 될 수도 있다.
  - ▸ 출발(`megagen-thread-depth-standard-vs-deep-overview`) 세줄: 메가젠 "ST(기본형) vs Deep Thread" 질문에 가장 가까운 보유 근거는 Kwon 2026 RCT(단일맹검 n=54, 완전 가이드 즉시식립, 연세대, 12개월)로, 스레드 깊이만 다른 ST(MST)·Deep(MDT)를 비교했고 메가젠 부분 자금·R2GATE 계획이나 구체적 제품명은 논문에 없다. 더 깊은 스레드는 삽입토크를 높였으나(43.89 vs 40.00 Ncm, ≥40 Ncm 14/18 vs 12/18) ISQ·12개월 변연골 소실 이득은 없었고(p>0.30, −0.53 vs −0

- `megagen-thread-depth-standard-vs-deep-overview` [overviews] (HIGH-no-target, '뒤집' · 뒤집음)
  - **근거 문장**: 맥락에 따라 방향이 뒤집힌다 — Baldi 2018(메가젠 AnyRidge, n=75)은 50 Ncm 초과 토크에 ISQ 이득 없이 실패 집중, Khaohoen 2023은 D3/D4 저밀도골에서 더 깊은 스레드를 권고 — 즉 "연골에서 토크 임계값 맞출 땐 Deep, 가이드 각도 정밀도가 우선이면 ST", 그리고 토크가 아닌 ISQ로 실제 고정을 확인하라.
  - ▸ 출발(`megagen-thread-depth-standard-vs-deep-overview`) 세줄: 메가젠 "ST(기본형) vs Deep Thread" 질문에 가장 가까운 보유 근거는 Kwon 2026 RCT(단일맹검 n=54, 완전 가이드 즉시식립, 연세대, 12개월)로, 스레드 깊이만 다른 ST(MST)·Deep(MDT)를 비교했고 메가젠 부분 자금·R2GATE 계획이나 구체적 제품명은 논문에 없다. 더 깊은 스레드는 삽입토크를 높였으나(43.89 vs 40.00 Ncm, ≥40 Ncm 14/18 vs 12/18) ISQ·12개월 변연골 소실 이득은 없었고(p>0.30, −0.53 vs −0

- `interdental-cleaning-devices-synthesis` [overviews] (HIGH-no-target, '반박' · 반박)
  - **근거 문장**: > **모범답안**: IDB 1순위 근거: ① Carrouel 2026 RCT(임신 치은염 n=323): 보정교차비 OR 3.14로 출혈 소실의 최강 독립 예측인자, BOP 56%→12%(−79.6%) ② Kotsakis 2018 베이지안 NMA(RCT 22편, 도구 10종): IDB가 최선일 확률 64.7%, 치은지수·치태지수 감소 1위. 치실 한정 이유: Jung 2025(n=37 전향)에서 치실 술식(Flossing Performance Score) 교육으로 향상시켜도 치태 제거는 개선되지 않고 술식과 무관(p=.112) — "기술만 가르치면 된다"는 통념 반박. 치실은 IDB가 들어가지 않는 **좁은/정상 접촉**에만 한정 적용.
  - ▸ 출발(`interdental-cleaning-devices-synthesis`) 세줄: 치간 청소도구 26편 종합(+토스픽법 overview), Cochrane 우산 SR(Worthington 2019, RCT 35편·n=3929: 치실/치간칫솔+칫솔질이 칫솔질 단독보다 나을 가능성은 있으나 low~very low certainty, 치간 우식 평가 연구 0편)이 전체 틀을 제공: 보편적 우승 도구 없음 — **순응도가 도구보다 중요**(Yilmaz 2025 RCT n=54: 고무 치간 픽 12.61주 vs 치실 4.96주 규칙적 사용, p=0.003; Jung 2025 n=37: 

- `uv-photofunctionalization-dental-implants` [overviews] (HIGH-no-target, '반론' · 반론)
  - **근거 문장**: **근거 갱신(2026-11) — 단일 UVC로 충분한가?**: Yin 2025(동물, 3D 프린팅 다공성 Ti6Al4V)에서 복합 파장 UV-AC(270+365 nm)가 단일 UVC(270 nm)보다 BIC·ALP·YAP 핵 전좌 모두 우세 — "UVC 충분" 가정에 반론. 기전: UV-AC만이 integrin β1/vinculin/talin → actin/myosin → YAP 전좌 전체 연쇄 완성.
  - ▸ 출발(`uv-photofunctionalization-dental-implants`) 세줄: 19편 종합(기전 in-vitro 5·세균 in-vitro 1·증례 1·SR/MA 2·전향 2·RCT 2·서술고찰 3·SR 1·동물 1·in-vitro 1): UV 광기능화는 보관 중 축적된 탄화수소를 제거(상업용 임플란트 표면탄소 최대 76.5%; 화학적으로는 기름이 아니라 카르복실기-양이온 브리징 결합의 소형 유기산 — Wagstaffe 2019)해 형태 보존 그대로 초친수성(접촉각 ≈0°)·양전하를 복원하는 체어사이드 표면 재활성화 기술로 골·연조직·세균 3계면에 작용한다. 가장 강하고 일관

- `plasma-surface-treatment-dental-implants` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: **2026-08 addition — device parameter audit.** Full device-parameter table is in **§ 한국 체어사이드 DBD — 디바이스 파라미터** above. Summary: every Korean chairside device (MegaGen, Plasmapp) is a **gas-free DBD running 15 s–2 min** — fundamentally different from the lab-grade Diener argon-chamber (10–15 min). The apparent contradiction between "Korean vacuum plasma ≈ 1 min" and "vacuum plasma = slow" arises fr
  - ▸ 출발(`plasma-surface-treatment-dental-implants`) 세줄: 위키 29편(리뷰·SR/MA 6 + 동물 9 + 사람 임상 3 + in vitro 10 + 안전성 1) + 관련 위키 7편 종합: 저온/비열 대기압 플라즈마(Cold Atmospheric Plasma, CAP)는 티타늄 표면 생물학적 노화를 역전(탄소↓·친수성/표면에너지↑·형태/조성 불변)하여 ① 골유착 촉진 ② 제염 두 역할을 수행. 사람 근거(RCT 2 + 코호트 1)는 작고 부분적으로 유의한 *초기* 안정성 이득(Stacchi RCT: 임플란트 안정성 지수(ISQ) 60/90일에만 유의; K

- `immediate-implant-infected-sites-decision` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: > - **증거 구조**: Pranckeviciene 2024 SR+MA (대조연구 6편·환자 271명, 앵커)·Saijeva 2020 SR+MA (9편, n=2,281)·AlMugeiren 2024 MA (RCT 10편, n=849)·Amato 2025 후향적 (n=143, 2–12년 추적) 포함 초기 10편에, 2026-09-29 갱신에서 Elaskary 2024를 포함해 총 21편이 되도록 10편(상충 MA 1·후향/비교 코호트 4·증례/증례군 5)을 추가.
  - ▸ 출발(`immediate-implant-infected-sites-decision`) 세줄: 21편(SR+MA 4·SR 1·MA 1·전향/비교 5·후향 5·증례/증례군 5; 2015–2026) 합성: 핵심 변수는 '감염 자체'가 아닌 **감염 유형** — 만성 치근단 병변(chronic periapical lesion)은 철저한 소파+항생제 예방 시 비감염 부위와 생존율 동등(RR=0.99, Saijeva 2020; Pranckeviciene 2024 SR+MA); 급성 화농성 농양(acute purulent abscess)은 8–12주 조기식립(Early placement)이 24개월 

- `immediate-implant-infected-sites-decision` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: > - **상충 근거 (갱신 2026-09-29)**: de Oliveira-Neto 2019 MA(8편·임플란트 935개)는 감염 부위 즉시식립의 **실패 RR 2.99**(95% CI 1.04–8.56, p=0.04)로 위 "차이 없음"과 반대다. 신뢰구간 하한이 1.04이고 전 연구가 비무작위 2군·비뚤림 위험 불명확~높음이며 감염 유형(급성/만성, 근관성/치주성)을 나누지 않아, 이 오버뷰의 핵심 명제(감염 **유형**이 변수)를 검증하지도 반박하지도 못한다 — 그 논문 저자도 유형별 층화를 향후 과제로 제시.
  - ▸ 출발(`immediate-implant-infected-sites-decision`) 세줄: 21편(SR+MA 4·SR 1·MA 1·전향/비교 5·후향 5·증례/증례군 5; 2015–2026) 합성: 핵심 변수는 '감염 자체'가 아닌 **감염 유형** — 만성 치근단 병변(chronic periapical lesion)은 철저한 소파+항생제 예방 시 비감염 부위와 생존율 동등(RR=0.99, Saijeva 2020; Pranckeviciene 2024 SR+MA); 급성 화농성 농양(acute purulent abscess)은 8–12주 조기식립(Early placement)이 24개월 

- `immediate-implant-infected-sites-decision` [overviews] (HIGH-no-target, 'Contradict' · 반박·충돌)
  - **근거 문장**: **Contradicting evidence — de Oliveira-Neto 2019 [확인].** This MA (8 non-randomized two-group studies, 935 implants, all with antibiotics) reports a failure RR of 2.99 (95% CI 1.04–8.56) for infected vs non-infected sites, the only held synthesis with a significant survival penalty; AlMugeiren 2024 cannot be counted either way (its pooled OR of 2.08 contradicts its own CI, 1.56–1.79). Saijeva 2020 
  - ▸ 출발(`immediate-implant-infected-sites-decision`) 세줄: 21편(SR+MA 4·SR 1·MA 1·전향/비교 5·후향 5·증례/증례군 5; 2015–2026) 합성: 핵심 변수는 '감염 자체'가 아닌 **감염 유형** — 만성 치근단 병변(chronic periapical lesion)은 철저한 소파+항생제 예방 시 비감염 부위와 생존율 동등(RR=0.99, Saijeva 2020; Pranckeviciene 2024 SR+MA); 급성 화농성 농양(acute purulent abscess)은 8–12주 조기식립(Early placement)이 24개월 

- `complete-denture-ovd-determination-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: > - **[2026-11-22] 유치악 전악 수복에서의 OVD (Sun 2022, 서술 리뷰)**: 생리적 OVD는 고정점이 아니라 범위다. 전치부 ≤5 mm 증가는 안전하다고 판단되며, 초기 증상은 1–2주 내 소실됐다. OVD 감소 자체가 측두하악장애 (Temporomandibular Disorder, TMD)의 원인이라는 근거는 없다. 한국인 기준값(전정 거리 20.8/17.3/35.0 mm)을 제공한다. 교합기에서 증가량을 정하고 임시보철로 구내 검증하는 2단계 워크플로를 제안한다. Matsuda 2014의 '+5 mm 즉각 반응'과는 측정 시점(즉시 vs 적응 후)이 달라 상충하지 않는다. [확인]
  - ▸ 출발(`complete-denture-ovd-determination-overview`) 세줄: 10편 종합(Fayad 2025 종합리뷰, Alhajj 2017 방법 분류, Goyal 2026 안면계측 SR+MA, Khan 2023 검지 RCT, Matsuda 2014 EEG 결과, Sheppard 1975 두부계측 안정위, Satin 2023 OVD 전달 정확도): 총의치 OVD를 정확히 잡는 단일 신뢰 기법 없음 — 안정위는 불안정(연조직이 골격 변화를 가리고, 의치 장착 시 이동, Sheppard 1975); 안면계측은 보조지표(엄지 길이 r≈0.63 최강, I²=99%, Goyal 2

- `complete-denture-ovd-determination-overview` [overviews] (HIGH-no-target, '뒤집' · 뒤집음)
  - **근거 문장**: 10편 종합(Fayad 2025 종합리뷰, Alhajj 2017 방법 분류, Goyal 2026 안면계측 SR+MA, Khan 2023 검지 RCT, Matsuda 2014 EEG 결과, Sheppard 1975 두부계측 안정위, Satin 2023 OVD 전달 정확도): 총의치 OVD를 정확히 잡는 단일 신뢰 기법 없음 — 안정위는 불안정(연조직이 골격 변화를 가리고, 의치 장착 시 이동, Sheppard 1975); 안면계측은 보조지표(엄지 길이 r≈0.63 최강, I²=99%, Goyal 2026)이며, 검지법을 의치 제작까지 밀고 간 RCT(Khan 2023, 여성 r=0.966·1주 만족 97%)도 이 판정을 **뒤집지 못한다**(상관≠개별환자 정확도, 1주는 너무 짧음).
  - ▸ 출발(`complete-denture-ovd-determination-overview`) 세줄: 10편 종합(Fayad 2025 종합리뷰, Alhajj 2017 방법 분류, Goyal 2026 안면계측 SR+MA, Khan 2023 검지 RCT, Matsuda 2014 EEG 결과, Sheppard 1975 두부계측 안정위, Satin 2023 OVD 전달 정확도): 총의치 OVD를 정확히 잡는 단일 신뢰 기법 없음 — 안정위는 불안정(연조직이 골격 변화를 가리고, 의치 장착 시 이동, Sheppard 1975); 안면계측은 보조지표(엄지 길이 r≈0.63 최강, I²=99%, Goyal 2

- `postop-analgesic-first-line-guideline-opioid-route-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: - **Preemptive IV Ibuprofen이 24h opioid 사용 45% 감소** (위약 대비, p<0.001) — 본 overview §4의 "Third molar preemptive NSAID 무효"(Costa 2015, 경구)와 상충하는 것처럼 보이나, 전신마취 하 대수술(비-치과 general surgery) 데이터가 대부분이라 third molar에 직접 외삽 불가 — **투여 경로(IV vs 경구) 자체의 약동학 차이**(빠른 혈중농도 도달)가 두 결과의 방향 차이를 설명할 가능성.
  - ▸ 출발(`postop-analgesic-first-line-guideline-opioid-route-overview`) 세줄: 이 하위 종합은 모체 술후 진통제 종합의 처방 핵심을 담는다: 1차 ibuprofen + acetaminophen 병용, 투약 패턴, ADA 2024 임상 진료지침, 오피오이드 회피, 정맥투여 NSAID. ibuprofen + acetaminophen 병용이 발치 후 가장 효과적인 비오피오이드 요법이고, 두 약물을 교대로 쓰면 구제 약물 사용이 줄었으며, 오피오이드가 이를 능가한 적은 없다. ADA 2024 지침은 단순 발치 후 오피오이드에 반대하고 외과 발치에서 비오피오이드가 듣지 않을 때만 최

- `regenerative-endodontics-rep-overview` [overviews] (SOFT→vitali-2025-preoperative-factors-prognosis-regenerative-endodontic, 'whereas' · 반면(대조))
  - **근거 문장**: - [[dental-trauma/vitali-2025-preoperative-factors-prognosis-regenerative-endodontic]] [sr+ma, abstract-only] — meta-analysis of 20 studies: healing exceeded 81% whatever the preoperative factor, whereas root development failed more often after trauma-related necrosis than after an anatomic anomaly (3.59×) and with a pre-existing apical lesion (2.55×), at very low certainty. Consent should separat
  - ▸ 출발(`regenerative-endodontics-rep-overview`) 세줄: 미성숙 영구치 치수괴사 6편 종합: 재생근관치료(Regenerative Endodontic Procedure, REP)/혈관재생과 무기삼산화물집합체 치근단 폐쇄(MTA Apical Plug, MAP)의 생존율(97.8% vs 97.1%)·성공률(91.3% vs 94.6%)은 동등(Torabinejad 2017 SR+MA, LOW 근거); 치근 발육은 엇갈린다: Stefanidou 2024는 REP 우위, Panda 2022는 치근 길이 유의차 없음(벽 두께는 통합 안 함). 소독 약제: 수산화칼슘
  - ▸ 대상(`vitali-2025-preoperative-factors-prognosis-regenerative-endodontic`) 세줄: SR+MA (6개 데이터베이스 + 회색문헌; 20편 — 관찰연구 13 + RCT 7; Newcastle-Ottawa 및 Cochrane RoB 2 평가; GRADE; 비율 및 RR 메타분석): 재생근관치료(Regenerative Endodontic Procedure, REP) 예후에 영향하는 술전 인자 규명 — 외상은 REP 대상인 미성숙치 치수괴사의 주요 원인. REP 임상·방사선학적 치유는 술전 인자와 무관하게 81% 초과; 그러나 치근발육이라는 더 어려운 결과지표는 인자에 민감 — 외상성 치

- `immediate-implant-decision-ladder` [overviews] (HIGH-no-target, '뒤집' · 뒤집음)
  - **근거 문장**: > - **Tonetti 2017과 반대 방향 결과의 해석 (2026-12-15)**: 무판막·최대 구개측·간극 이식·즉시 임시수복(Flapless Immediate Implant Placement and Provisionalization, FIIPP) 다기관 증례군(Groenendijk 2023, 3년 83명)은 PES 부적절 2%로 Tonetti RCT의 42%와 대조된다. 대조군 없는 선택 증례라 RCT를 뒤집지 않고, Tonetti가 스스로 꼽은 원인(일차봉합 시도·임시수복 없음)을 바꾼 프로토콜에서는 결과가 좋다는 **조건부** 신호로 읽는다.
  - ▸ 출발(`immediate-implant-decision-ladder`) 세줄: 발치 후 즉시식립(Immediate Implant Placement, IIP) 허브 사다리 — 보유 ~285편 중 ~135편을 직접 인용해 5축(식립 시기·부위 선택·술식·연조직 보강·부하 시기)으로 정리하고, 각 축의 깊이는 형제 overview ~20개로 위임. 식립 시기에 따른 생존율 차이는 있더라도 작으므로(풀링 추정치 약 0–4%p; Patel 2023: 97.4% vs 97.5%; 심미부 Type 1A 5년 95.8%, Wittneben 2023) 실제 결정 기준은 합병증·심미·식립×부

- `immediate-implant-decision-ladder` [overviews] (HIGH-no-target, '뒤집' · 뒤집음)
  - **근거 문장**: **보강 근거 — Tonetti 2017과 "반대" 결과의 위치 (2026-12-15).** Groenendijk 2023 다기관 증례군은 즉시식립의 PES 부적절을 2%로 보고해 Tonetti 2017의 42%와 정반대처럼 보인다. 그러나 두 연구는 바로 결과를 가른 변수에서 다르다: Tonetti는 Bio-Oss+Bio-Gide 후 일차봉합을 시도했고(실제 달성 62% vs 지연 82%) 즉시 임시수복 없이 접착 브릿지를 썼으며, 고찰에서 스스로 "임시수복을 하지 않은 선택이 결과에 영향을 주었을 수 있다"고 적었다. Groenendijk는 무판막·최대 구개측 식립·간극 이식·즉시 나사유지 임시수복을 쓰고 치주염·다량 흡연을 제외했으며 구개측 골 ≥5 mm를 요구했다. → 단일군·17% 탈락·제조사 지원
  - ▸ 출발(`immediate-implant-decision-ladder`) 세줄: 발치 후 즉시식립(Immediate Implant Placement, IIP) 허브 사다리 — 보유 ~285편 중 ~135편을 직접 인용해 5축(식립 시기·부위 선택·술식·연조직 보강·부하 시기)으로 정리하고, 각 축의 깊이는 형제 overview ~20개로 위임. 식립 시기에 따른 생존율 차이는 있더라도 작으므로(풀링 추정치 약 0–4%p; Patel 2023: 97.4% vs 97.5%; 심미부 Type 1A 5년 95.8%, Wittneben 2023) 실제 결정 기준은 합병증·심미·식립×부

- `immediate-implant-decision-ladder` [overviews] (HIGH-far→ji-2025-socket-shield-conventional-network-ma, '뒤집' · 뒤집음)
  - **근거 문장**: **보강 근거 — 연조직 rung의 2026-12 보정.** (1) **CTG**: Torra-Moneny 2024는 CTG의 효과가 치은연을 "올리는" 것보다 "유지하는" 쪽이라고 정리했고, de Rubertis 2025는 부가술식 전체가 조직 안정성을 조금 올리는 대신 단기 통증을 늘린다고 보였다. 흥미롭게도 Slagter 2014 회귀에서는 CTG가 MBL >0.5 mm의 위험인자(OR 4.56)로 나왔다 — CTG를 고위험 증례에 선택적으로 쓴 데서 오는 적응증 교란으로 읽는 것이 자연스럽고, CTG의 연조직 이득(Seyssens 2021·Azadi 2025)을 뒤집지 않는다. 같은 회귀에서 지연 임시치관(OR 58)과 피판(OR 19.9)이 더 강한 신호였다(초록만 보유, 넓은 OR). (2) **
  - ▸ 출발(`immediate-implant-decision-ladder`) 세줄: 발치 후 즉시식립(Immediate Implant Placement, IIP) 허브 사다리 — 보유 ~285편 중 ~135편을 직접 인용해 5축(식립 시기·부위 선택·술식·연조직 보강·부하 시기)으로 정리하고, 각 축의 깊이는 형제 overview ~20개로 위임. 식립 시기에 따른 생존율 차이는 있더라도 작으므로(풀링 추정치 약 0–4%p; Patel 2023: 97.4% vs 97.5%; 심미부 Type 1A 5년 95.8%, Wittneben 2023) 실제 결정 기준은 합병증·심미·식립×부

- `immediate-implant-decision-ladder` [overviews] (AMBIG→socket-shield-technique-overview, '뒤집' · 뒤집음)
  - **근거 문장**: **보강 근거 — 연조직 rung의 2026-12 보정.** (1) **CTG**: Torra-Moneny 2024는 CTG의 효과가 치은연을 "올리는" 것보다 "유지하는" 쪽이라고 정리했고, de Rubertis 2025는 부가술식 전체가 조직 안정성을 조금 올리는 대신 단기 통증을 늘린다고 보였다. 흥미롭게도 Slagter 2014 회귀에서는 CTG가 MBL >0.5 mm의 위험인자(OR 4.56)로 나왔다 — CTG를 고위험 증례에 선택적으로 쓴 데서 오는 적응증 교란으로 읽는 것이 자연스럽고, CTG의 연조직 이득(Seyssens 2021·Azadi 2025)을 뒤집지 않는다. 같은 회귀에서 지연 임시치관(OR 58)과 피판(OR 19.9)이 더 강한 신호였다(초록만 보유, 넓은 OR). (2) **
  - ▸ 출발(`immediate-implant-decision-ladder`) 세줄: 발치 후 즉시식립(Immediate Implant Placement, IIP) 허브 사다리 — 보유 ~285편 중 ~135편을 직접 인용해 5축(식립 시기·부위 선택·술식·연조직 보강·부하 시기)으로 정리하고, 각 축의 깊이는 형제 overview ~20개로 위임. 식립 시기에 따른 생존율 차이는 있더라도 작으므로(풀링 추정치 약 0–4%p; Patel 2023: 97.4% vs 97.5%; 심미부 Type 1A 5년 95.8%, Wittneben 2023) 실제 결정 기준은 합병증·심미·식립×부

- `immediate-implant-decision-ladder` [overviews] (AMBIG→ebrahim-2026-vestibular-socket-therapy-immediate-implant-rct, '뒤집' · 뒤집음)
  - **근거 문장**: **보강 근거 — 연조직 rung의 2026-12 보정.** (1) **CTG**: Torra-Moneny 2024는 CTG의 효과가 치은연을 "올리는" 것보다 "유지하는" 쪽이라고 정리했고, de Rubertis 2025는 부가술식 전체가 조직 안정성을 조금 올리는 대신 단기 통증을 늘린다고 보였다. 흥미롭게도 Slagter 2014 회귀에서는 CTG가 MBL >0.5 mm의 위험인자(OR 4.56)로 나왔다 — CTG를 고위험 증례에 선택적으로 쓴 데서 오는 적응증 교란으로 읽는 것이 자연스럽고, CTG의 연조직 이득(Seyssens 2021·Azadi 2025)을 뒤집지 않는다. 같은 회귀에서 지연 임시치관(OR 58)과 피판(OR 19.9)이 더 강한 신호였다(초록만 보유, 넓은 OR). (2) **
  - ▸ 출발(`immediate-implant-decision-ladder`) 세줄: 발치 후 즉시식립(Immediate Implant Placement, IIP) 허브 사다리 — 보유 ~285편 중 ~135편을 직접 인용해 5축(식립 시기·부위 선택·술식·연조직 보강·부하 시기)으로 정리하고, 각 축의 깊이는 형제 overview ~20개로 위임. 식립 시기에 따른 생존율 차이는 있더라도 작으므로(풀링 추정치 약 0–4%p; Patel 2023: 97.4% vs 97.5%; 심미부 Type 1A 5년 95.8%, Wittneben 2023) 실제 결정 기준은 합병증·심미·식립×부

- `immediate-implant-decision-ladder` [overviews] (AMBIG→implants-soft-tissue-km-augmentation-techniques, '뒤집' · 뒤집음)
  - **근거 문장**: **보강 근거 — 연조직 rung의 2026-12 보정.** (1) **CTG**: Torra-Moneny 2024는 CTG의 효과가 치은연을 "올리는" 것보다 "유지하는" 쪽이라고 정리했고, de Rubertis 2025는 부가술식 전체가 조직 안정성을 조금 올리는 대신 단기 통증을 늘린다고 보였다. 흥미롭게도 Slagter 2014 회귀에서는 CTG가 MBL >0.5 mm의 위험인자(OR 4.56)로 나왔다 — CTG를 고위험 증례에 선택적으로 쓴 데서 오는 적응증 교란으로 읽는 것이 자연스럽고, CTG의 연조직 이득(Seyssens 2021·Azadi 2025)을 뒤집지 않는다. 같은 회귀에서 지연 임시치관(OR 58)과 피판(OR 19.9)이 더 강한 신호였다(초록만 보유, 넓은 OR). (2) **
  - ▸ 출발(`immediate-implant-decision-ladder`) 세줄: 발치 후 즉시식립(Immediate Implant Placement, IIP) 허브 사다리 — 보유 ~285편 중 ~135편을 직접 인용해 5축(식립 시기·부위 선택·술식·연조직 보강·부하 시기)으로 정리하고, 각 축의 깊이는 형제 overview ~20개로 위임. 식립 시기에 따른 생존율 차이는 있더라도 작으므로(풀링 추정치 약 0–4%p; Patel 2023: 97.4% vs 97.5%; 심미부 Type 1A 5년 95.8%, Wittneben 2023) 실제 결정 기준은 합병증·심미·식립×부

- `immediate-implant-decision-ladder` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: 2. **CTG 대체** — 환자 거부·공여부 부담 시. 두께 목표면 ADM이 식립 시 CTG와 가장 가까웠다(Avila-Ortiz 2026, 즉시식립 비특이). 체적안정형 콜라겐 기질(VCMX)은 식립 시 CTG보다 열위였다(0.89 mm, 같은 NMA). 반면 pairwise MA는 동등으로 보고해 결과가 상충한다(Rios-Osorio 2025). 즉시식립 NMA(Azadi 2025)에서는 재료 간 차이가 대부분 비유의였다. 이전 판의 "두층 collagen matrix (Fibro-Gide)" 표기는 두 재료를 섞은 것이므로 삭제했다(Fibro-Gide는 VCMX로 분류됨, Rios-Osorio 2025 페이지). 대체재의 이득은 통증·이환이 적다는 점이고, 두께 이득은 CTG보다 작거나 불확실하다고 
  - ▸ 출발(`immediate-implant-decision-ladder`) 세줄: 발치 후 즉시식립(Immediate Implant Placement, IIP) 허브 사다리 — 보유 ~285편 중 ~135편을 직접 인용해 5축(식립 시기·부위 선택·술식·연조직 보강·부하 시기)으로 정리하고, 각 축의 깊이는 형제 overview ~20개로 위임. 식립 시기에 따른 생존율 차이는 있더라도 작으므로(풀링 추정치 약 0–4%p; Patel 2023: 97.4% vs 97.5%; 심미부 Type 1A 5년 95.8%, Wittneben 2023) 실제 결정 기준은 합병증·심미·식립×부

- `immediate-implant-decision-ladder` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: - 축 1 timing classification = [확인] (Hamilton 2023 ITI + Chen 2014 + Qian 2024 NMA + Gallucci 2026 조합 SR). 생존 무차이 vs 열위는 상충(Garcia-Sanchez 2022·Patel 2023 무차이, Cosyn 2019·Mello 2017·Findler 2026 열위); Cosyn의 RCT 하위군도 같은 추정치라 연구설계만으로는 설명되지 않음.
  - ▸ 출발(`immediate-implant-decision-ladder`) 세줄: 발치 후 즉시식립(Immediate Implant Placement, IIP) 허브 사다리 — 보유 ~285편 중 ~135편을 직접 인용해 5축(식립 시기·부위 선택·술식·연조직 보강·부하 시기)으로 정리하고, 각 축의 깊이는 형제 overview ~20개로 위임. 식립 시기에 따른 생존율 차이는 있더라도 작으므로(풀링 추정치 약 0–4%p; Patel 2023: 97.4% vs 97.5%; 심미부 Type 1A 5년 95.8%, Wittneben 2023) 실제 결정 기준은 합병증·심미·식립×부

- `immediate-implant-decision-ladder` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: - 축 2 site selection = [확인] (Meijer 2024 10y RCT 중심; 부위 위험은 Aung 2024·Yang 2026 후향). 감염 socket은 상충(Pranckeviciene 2024 vs de Oliveira-Neto 2019).
  - ▸ 출발(`immediate-implant-decision-ladder`) 세줄: 발치 후 즉시식립(Immediate Implant Placement, IIP) 허브 사다리 — 보유 ~285편 중 ~135편을 직접 인용해 5축(식립 시기·부위 선택·술식·연조직 보강·부하 시기)으로 정리하고, 각 축의 깊이는 형제 overview ~20개로 위임. 식립 시기에 따른 생존율 차이는 있더라도 작으므로(풀링 추정치 약 0–4%p; Patel 2023: 97.4% vs 97.5%; 심미부 Type 1A 5년 95.8%, Wittneben 2023) 실제 결정 기준은 합병증·심미·식립×부

- `immediate-implant-decision-ladder` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: - 축 4 soft tissue augmentation = [확인] CTG · provisional · CHA, [확인]+합병증 인지 SST (신규 RCT·NMA는 ≤1년). VST는 우위 미입증(두 SR 모두 GRADE 매우 낮음·단일 네트워크). CTG 대체재 순위는 즉시식립 비특이 NMA(Avila-Ortiz 2026)와 pairwise MA(Rios-Osorio 2025)가 VCMX에서 상충.
  - ▸ 출발(`immediate-implant-decision-ladder`) 세줄: 발치 후 즉시식립(Immediate Implant Placement, IIP) 허브 사다리 — 보유 ~285편 중 ~135편을 직접 인용해 5축(식립 시기·부위 선택·술식·연조직 보강·부하 시기)으로 정리하고, 각 축의 깊이는 형제 overview ~20개로 위임. 식립 시기에 따른 생존율 차이는 있더라도 작으므로(풀링 추정치 약 0–4%p; Patel 2023: 97.4% vs 97.5%; 심미부 Type 1A 5년 95.8%, Wittneben 2023) 실제 결정 기준은 합병증·심미·식립×부

- `hypertension-antihypertensive-implant-outcomes-overview` [overviews] (HIGH-no-target, 'counterpoint' · 반대 논점)
  - **근거 문장**: A critical counterpoint is that survival does not equal success: antihypertensive users who retain all implants still carry an OR 7.38 for peri-implantitis (Seki 2020), and a perioperative BP surge occurs in 26.77% of implant-plus-bone-augmentation cases (Liu 2024), mandating intraoperative monitoring.
  - ▸ 출발(`hypertension-antihypertensive-implant-outcomes-overview`) 세줄: 고품질 SR+MA(Hamadé 2024; 21,066개, 24편) 기준 고혈압 자체는 임플란트 실패 위험을 유의하게 높이지 않으나(OR 1.100, p=0.671), 진짜 임상 신호는 항고혈압약 복용 여부 — 복용군은 3개 독립 코호트에서 일관되게 정상혈압 대조군보다 낮은 실패율(Wu 2016 HR 0.12; Masri 2024 2.29% vs 4.33%, 단 보정 후 p=.059; Chidiac 2026 HR 0.23). 미복용 고혈압이 최악의 상태(Masri 2024 환자 수준 28.6% vs

- `hypertension-antihypertensive-implant-outcomes-overview` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: 1. **RAAS inhibitors (ACEi/ARB)**: Block angiotensin II → RANKL reduction → osteoclast suppression. The foundational animal mechanism (Shimizu 2008, FASEB J): Ang II activates osteoblast AT1 receptors → RANKL upregulation → osteoclastogenesis; olmesartan completely blocks this pathway; AT1a knockout mice show no OVX-induced bone loss. Human confirmation at three levels: ISQ (Saravi 2021: +3.59, p=
  - ▸ 출발(`hypertension-antihypertensive-implant-outcomes-overview`) 세줄: 고품질 SR+MA(Hamadé 2024; 21,066개, 24편) 기준 고혈압 자체는 임플란트 실패 위험을 유의하게 높이지 않으나(OR 1.100, p=0.671), 진짜 임상 신호는 항고혈압약 복용 여부 — 복용군은 3개 독립 코호트에서 일관되게 정상혈압 대조군보다 낮은 실패율(Wu 2016 HR 0.12; Masri 2024 2.29% vs 4.33%, 단 보정 후 p=.059; Chidiac 2026 HR 0.23). 미복용 고혈압이 최악의 상태(Masri 2024 환자 수준 28.6% vs

- `hypertension-antihypertensive-implant-outcomes-overview` [overviews] (HIGH-no-target, 'counterpoint' · 반대 논점)
  - **근거 문장**: Seki 2020 is the most important counterpoint in this corpus. In a 7-year TiUnite cohort, antihypertensive users and non-users had **identical implant survival (0 losses in both groups)**, yet the antihypertensive group had dramatically higher **peri-implantitis prevalence**: 26.5% vs 4.7% (implant level, OR 7.38; at patient level 30.8% vs 9.1%, not significant). Marginal bone loss was also greater
  - ▸ 출발(`hypertension-antihypertensive-implant-outcomes-overview`) 세줄: 고품질 SR+MA(Hamadé 2024; 21,066개, 24편) 기준 고혈압 자체는 임플란트 실패 위험을 유의하게 높이지 않으나(OR 1.100, p=0.671), 진짜 임상 신호는 항고혈압약 복용 여부 — 복용군은 3개 독립 코호트에서 일관되게 정상혈압 대조군보다 낮은 실패율(Wu 2016 HR 0.12; Masri 2024 2.29% vs 4.33%, 단 보정 후 p=.059; Chidiac 2026 HR 0.23). 미복용 고혈압이 최악의 상태(Masri 2024 환자 수준 28.6% vs

- `vertical-root-fracture-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: 위험은 50세 초과 (aOR 3.20)·대구치/소구치·재근관치료 (1–5년 OR 12.19; 2회 이상 최대 87.9)·대구치의 근단부(치경부 아님) 상아질 과삭제 (aOR 12.9)에 집중되고 포스트 결과는 층화별로 상충; 진단은 다각도 치근단방사선 (민감도 0.518) → 소FOV CBCT (0.708; 불완전 파절 0.522, 금속 포스트 0.560, GRADE very low) → 치주내시경·탐색 수술의 사다리이며, MRI·PCCT·OCT·AI는 아직 ex vivo 또는 소표본.
  - ▸ 출발(`vertical-root-fracture-overview`) 세줄: 보유 논문 37편 종합: ESE 입장문(Patel 2025)은 수직치근파절 (VRF)을 종축 균열 스펙트럼의 말단에 두고 비근관충전치/근관충전치 VRF로 분리; 유병률은 분모가 달라 서로 비교 불가 — 환자 단위 2.01% (Ek 2023) vs 근관충전치 단위 4–32% (Patel 2022/2025)·2–25% (Liao 2021), 수술 의뢰 실패치 18.7% (Hsiao 2020). 위험은 50세 초과 (aOR 3.20)·대구치/소구치·재근관치료 (1–5년 OR 12.19; 2회 이상 최대

- `vertical-root-fracture-overview` [overviews] (SOFT→shimizu-2021-evaluation-of-restorative-techniques-for, 'whereas' · 반면(대조))
  - **근거 문장**: Below the case series: [[cracked-tooth/sun-2024-a-novel-surgical-treatment-approach]] is a single premolar case (resin + iRoot BP Plus dual layer, retention forms, ~15 min extraoral, asymptomatic with ~3 mm probing at 24 months; first-layer material described inconsistently). Bench support for material choice: [[resin-bonding/li-2025-laboratory-study-on-reattachment-of]] — 4-META/MMA-TBB restored 
  - ▸ 출발(`vertical-root-fracture-overview`) 세줄: 보유 논문 37편 종합: ESE 입장문(Patel 2025)은 수직치근파절 (VRF)을 종축 균열 스펙트럼의 말단에 두고 비근관충전치/근관충전치 VRF로 분리; 유병률은 분모가 달라 서로 비교 불가 — 환자 단위 2.01% (Ek 2023) vs 근관충전치 단위 4–32% (Patel 2022/2025)·2–25% (Liao 2021), 수술 의뢰 실패치 18.7% (Hsiao 2020). 위험은 50세 초과 (aOR 3.20)·대구치/소구치·재근관치료 (1–5년 OR 12.19; 2회 이상 최대
  - ▸ 대상(`shimizu-2021-evaluation-of-restorative-techniques-for`) 세줄: 체외 (In-vitro) 실험 연구 (소 하악 절치 80개로 만든 300 um 파절 간극 모델, 5군 군당 n=16, 70 N 50,000회 주기부하로 저작 1개월 모사) — 4-META/MMA-TBB 레진 (Super-Bond) 대조군과 화학중합형 본딩제 + 청색 코어용 복합레진 (UB + ESTECORE) 조합 4종의 상아질 표면처리를 수직치근파절 (Vertical Root Fracture, VRF) 수복용으로 비교. EC-G군 (10% 구연산·3% 염화제2철 용액 "10-3" + UB + E

- `vertical-root-fracture-overview` [overviews] (AMBIG→li-2025-laboratory-study-on-reattachment-of, 'whereas' · 반면(대조))
  - **근거 문장**: Below the case series: [[cracked-tooth/sun-2024-a-novel-surgical-treatment-approach]] is a single premolar case (resin + iRoot BP Plus dual layer, retention forms, ~15 min extraoral, asymptomatic with ~3 mm probing at 24 months; first-layer material described inconsistently). Bench support for material choice: [[resin-bonding/li-2025-laboratory-study-on-reattachment-of]] — 4-META/MMA-TBB restored 
  - ▸ 출발(`vertical-root-fracture-overview`) 세줄: 보유 논문 37편 종합: ESE 입장문(Patel 2025)은 수직치근파절 (VRF)을 종축 균열 스펙트럼의 말단에 두고 비근관충전치/근관충전치 VRF로 분리; 유병률은 분모가 달라 서로 비교 불가 — 환자 단위 2.01% (Ek 2023) vs 근관충전치 단위 4–32% (Patel 2022/2025)·2–25% (Liao 2021), 수술 의뢰 실패치 18.7% (Hsiao 2020). 위험은 50세 초과 (aOR 3.20)·대구치/소구치·재근관치료 (1–5년 OR 12.19; 2회 이상 최대

- `vertical-root-fracture-overview` [overviews] (AMBIG→sun-2024-a-novel-surgical-treatment-approach, 'whereas' · 반면(대조))
  - **근거 문장**: Below the case series: [[cracked-tooth/sun-2024-a-novel-surgical-treatment-approach]] is a single premolar case (resin + iRoot BP Plus dual layer, retention forms, ~15 min extraoral, asymptomatic with ~3 mm probing at 24 months; first-layer material described inconsistently). Bench support for material choice: [[resin-bonding/li-2025-laboratory-study-on-reattachment-of]] — 4-META/MMA-TBB restored 
  - ▸ 출발(`vertical-root-fracture-overview`) 세줄: 보유 논문 37편 종합: ESE 입장문(Patel 2025)은 수직치근파절 (VRF)을 종축 균열 스펙트럼의 말단에 두고 비근관충전치/근관충전치 VRF로 분리; 유병률은 분모가 달라 서로 비교 불가 — 환자 단위 2.01% (Ek 2023) vs 근관충전치 단위 4–32% (Patel 2022/2025)·2–25% (Liao 2021), 수술 의뢰 실패치 18.7% (Hsiao 2020). 위험은 50세 초과 (aOR 3.20)·대구치/소구치·재근관치료 (1–5년 OR 12.19; 2회 이상 최대

- `vertical-root-fracture-overview` [overviews] (HIGH-no-target, 'Contradict' · 반박·충돌)
  - **근거 문장**: ### Contradictions and tensions found
  - ▸ 출발(`vertical-root-fracture-overview`) 세줄: 보유 논문 37편 종합: ESE 입장문(Patel 2025)은 수직치근파절 (VRF)을 종축 균열 스펙트럼의 말단에 두고 비근관충전치/근관충전치 VRF로 분리; 유병률은 분모가 달라 서로 비교 불가 — 환자 단위 2.01% (Ek 2023) vs 근관충전치 단위 4–32% (Patel 2022/2025)·2–25% (Liao 2021), 수술 의뢰 실패치 18.7% (Hsiao 2020). 위험은 50세 초과 (aOR 3.20)·대구치/소구치·재근관치료 (1–5년 OR 12.19; 2회 이상 최대

- `sinus-lift-graft-material-prf-overview` [overviews] (HIGH-no-target, '뒤집' · 뒤집음)
  - **근거 문장**: > - **재료 순위는 잔존골 높이(Residual Bone Height, RBH) 4 mm에서 뒤집힌다**: 네트워크 메타분석(NMA, RCT 67편)에서 RBH <4 mm은 이종골+동종골이, ≥4 mm은 자가골이 1위였다. 모든 재료가 GRADE 낮음이므로 "승자"가 아니라 "RBH에 따라 조건부로 고르라"는 근거다(Khijmatgar 2023). 2009년 메타분석(Handschel)의 "9개월 내 부하 시 자가골" 결론은 역사적 기준선이다. [확인]
  - ▸ 출발(`sinus-lift-graft-material-prf-overview`) 세줄: 이 하위 종합은 모체 측방창 상악동 거상 종합의 이식재 절을 담는다: PRF를 더한 DBBM, BCP, dpDTM, 이식 용량 계획, 그리고 재료 간 네트워크 메타분석 (Network Meta-Analysis, NMA) 결과(2026-10-21 추가). DBBM에 PRF를 더하면 신생골이 일관되게 늘고 잔존 이식재가 줄지만 부하 시 임플란트 안정성 지수 (Implant Stability Quotient, ISQ)는 바뀌지 않는다. 단일 재료 NMA에서 자가골이 1위이나 복합체(이종골+골수농축액 (

- `korean-university-hospital-implant-survival-cohorts-overview` [overviews] (SOFT→park-2016-long-term-outcomes-of-dental, 'whereas' · 반면(대조))
  - **근거 문장**: - **Age:** significant in [[implants/survival/jang-2011-a-retrospective-study-on-related]] (p = .048; lowest survival 66.67% in patients older than 79), whereas [[implants/survival/park-2016-long-term-outcomes-of-dental]] concludes age alone does not appear to affect survival in patients aged 65–89.
  - ▸ 출발(`korean-university-hospital-implant-survival-cohorts-overview`) 세줄: 한국 대학병원·치과대학병원 13편(2011–2026) 종합: 장기 생존율 코호트 8편, 좁은·짧은 임플란트 코호트 2편, 1년 롱넥 코호트 1편, 골흡수억제제 코호트 1편, 실패 예측 1편이며 대부분 단일기관 후향 설계. 임플란트 단위 누적생존율은 5–10년 이상에서 95–98%에 몰려 있고(고정체 파절 취약 RBM 임플란트 92.5% ~ 장애 환자 코호트 98.3%), 후기 실패는 임플란트주위염 또는 기계적 파절이 주였으며 코호트 간 재현된 위험인자는 피개의치 신호 정도뿐이었다. 이 수치는 인과
  - ▸ 대상(`park-2016-long-term-outcomes-of-dental`) 세줄: 65-89세 환자 346명의 임플란트 902개를 2-17년 추적한 후향적 연구로 생존율, 변연골 수준, Cox 회귀 기반 임플란트 상실 위험을 분석. 생존율은 임플란트 기준 95.39%, 환자 기준 99.98% (실패 29건); 변연골 소실 0.17 ± 0.71 mm; 실패는 65-69세에서 가장 많았고 70-74세보다 유의하게 높았으며 (P < 0.05) 임플란트 시스템에 따라 차이. 고령 환자의 임플란트 치료는 성공적이며 나이 자체는 생존율에 영향을 주지 않는 것으로 보임; 후향적이며 초록 기

- `korean-university-hospital-implant-survival-cohorts-overview` [overviews] (AMBIG→jang-2011-a-retrospective-study-on-related, 'whereas' · 반면(대조))
  - **근거 문장**: - **Age:** significant in [[implants/survival/jang-2011-a-retrospective-study-on-related]] (p = .048; lowest survival 66.67% in patients older than 79), whereas [[implants/survival/park-2016-long-term-outcomes-of-dental]] concludes age alone does not appear to affect survival in patients aged 65–89.
  - ▸ 출발(`korean-university-hospital-implant-survival-cohorts-overview`) 세줄: 한국 대학병원·치과대학병원 13편(2011–2026) 종합: 장기 생존율 코호트 8편, 좁은·짧은 임플란트 코호트 2편, 1년 롱넥 코호트 1편, 골흡수억제제 코호트 1편, 실패 예측 1편이며 대부분 단일기관 후향 설계. 임플란트 단위 누적생존율은 5–10년 이상에서 95–98%에 몰려 있고(고정체 파절 취약 RBM 임플란트 92.5% ~ 장애 환자 코호트 98.3%), 후기 실패는 임플란트주위염 또는 기계적 파절이 주였으며 코호트 간 재현된 위험인자는 피개의치 신호 정도뿐이었다. 이 수치는 인과

- `sinus-lift-lateral-2026-synthesis` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: > - **점막비후(Mucosal Thickening, MT)의 원인은 치성·치주성** — MT 자체는 임플란트 금기가 아님(Maska 2017: 93%에 MT·65%가 >5mm여도 임플란트·이식 생존율 100%, 치주질환 과거력만 유일 예측인자 p=0.004). 무엇이 MT를 만드는가는 정량화됨: Khalil 2024(992치)에서 발치 부위 대비 AOR이 치근단병소 치아 32.7·병소 없는 치아 19.8(병소 자체의 추가 효과는 약 1.7배), 중증치주염은 AOR 2.75이고(제1대구치 AOR 3.97은 원문 CI와 불일치), **발치된 부위가 MT 위험 최저** → 치아의 존재 자체가 MT의 odontogenic 동력. 잔존치조골높이(Residual Ridge Height, RRH)가 낮을수록 MT 심
  - ▸ 출발(`sinus-lift-lateral-2026-synthesis`) 세줄: 측방창(Lateral Window) 상악동거상술(Sinus Floor Elevation, SFE) 63편 허브 종합(7개 클러스터, 2026-11-24 무이식 클러스터 6 신설) — 슈나이더막 천공(Sinus Membrane Perforation, SMP)·부비동염·술식 변형·이식재/PRF 보조. 수리된 천공은 임플란트 식립 금기가 아님(임플란트 손실 ~4%, OR 1.35 비유의; Soares 2024 SR+MA 130편, Sala 2024 6,860개); 격벽(OR 4.03, HR 8.07)·

- `sinus-lift-lateral-2026-synthesis` [overviews] (HIGH-far→del-fabbro-2025-sinus-augmentation-materials-lateral-approach, 'contradict' · 반박·충돌)
  - **근거 문장**: Adding PRF to DBBM consistently increases new bone and lowers residual graft without changing ISQ at loading (Almutairi 2025; Motimath 2026). BCP outperforms DBBM histomorphometrically with no survival data (Alkandari 2025), and dpDTM rests on one small six-month RCT (Paetnukroh 2024). At the survival level, material choice does not separate: 49 lateral-approach RCTs showed no survival difference 
  - ▸ 출발(`sinus-lift-lateral-2026-synthesis`) 세줄: 측방창(Lateral Window) 상악동거상술(Sinus Floor Elevation, SFE) 63편 허브 종합(7개 클러스터, 2026-11-24 무이식 클러스터 6 신설) — 슈나이더막 천공(Sinus Membrane Perforation, SMP)·부비동염·술식 변형·이식재/PRF 보조. 수리된 천공은 임플란트 식립 금기가 아님(임플란트 손실 ~4%, OR 1.35 비유의; Soares 2024 SR+MA 130편, Sala 2024 6,860개); 격벽(OR 4.03, HR 8.07)·

- `statin-bone-healing-implant-osseointegration-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: > - **결론 (thesis)**: 스타틴 (Statin)–치과 골치유 문헌은 두 축으로 갈린다 — ⓐ 고지혈증 (Hyperlipidemia)은 골유착 (Osseointegration, OI)을 저해하는 **숙주 위험인자**, ⓑ 국소 스타틴은 골치유를 높이는 **치료 보조제** 후보. 두 축 모두 생물학적 타당성은 강하지만 인체 근거는 약하거나 상충한다.
  - ▸ 출발(`statin-bone-healing-implant-osseointegration-overview`) 세줄: 6편(서사적 리뷰 3편·동물 체계적 문헌고찰 1편·인체 분할구강 RCT 2편)이 스타틴 (Statin)과 치과 골치유를 두 축 — 고지혈증 (Hyperlipidemia)이라는 숙주 위험, 국소 스타틴이라는 치유 보조 치료 — 에서 다룬다. 고지혈증은 전임상·리뷰에서 골유착 (Osseointegration, OI)을 저해하지만 임상 신호는 상충(OR 5.1 vs 무관 코호트)하고, 발치와 국소 스타틴은 동물에선 일관되게 양성이나 인체에선 Degala 2018 (10 mg, Gelfoam, n=30)

- `statin-bone-healing-implant-osseointegration-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: > - **축 A 핵심 수치**: 2년 추적 연구 1편에서 고콜레스테롤혈증이 임플란트 주위염 (Peri-implantitis)·실패와 독립적으로 연관 (OR 5.1, P = 0.046, Sun 2023) — 그러나 다른 후향 코호트는 영향 없음. 즉 **임상 신호 자체가 상충**한다.
  - ▸ 출발(`statin-bone-healing-implant-osseointegration-overview`) 세줄: 6편(서사적 리뷰 3편·동물 체계적 문헌고찰 1편·인체 분할구강 RCT 2편)이 스타틴 (Statin)과 치과 골치유를 두 축 — 고지혈증 (Hyperlipidemia)이라는 숙주 위험, 국소 스타틴이라는 치유 보조 치료 — 에서 다룬다. 고지혈증은 전임상·리뷰에서 골유착 (Osseointegration, OI)을 저해하지만 임상 신호는 상충(OR 5.1 vs 무관 코호트)하고, 발치와 국소 스타틴은 동물에선 일관되게 양성이나 인체에선 Degala 2018 (10 mg, Gelfoam, n=30)

- `statin-bone-healing-implant-osseointegration-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: > - **축 B 인체 RCT는 상충**: Degala 2018 (n=30, 분할구강 (split-mouth)) 심바스타틴 (Simvastatin) **10 mg** + Gelfoam → 1·4·8·12주 모든 시점 방사선 골밀도 유의 증가 (P = .001). Katanec 2026 (n=9 파일럿) 심바스타틴 **1 mg** + cerabone® → 신생골 비율 (New Bone/Total Volume, NB/TV) 31.0% vs 26.2% (p=0.45), **유의차 없음**.
  - ▸ 출발(`statin-bone-healing-implant-osseointegration-overview`) 세줄: 6편(서사적 리뷰 3편·동물 체계적 문헌고찰 1편·인체 분할구강 RCT 2편)이 스타틴 (Statin)과 치과 골치유를 두 축 — 고지혈증 (Hyperlipidemia)이라는 숙주 위험, 국소 스타틴이라는 치유 보조 치료 — 에서 다룬다. 고지혈증은 전임상·리뷰에서 골유착 (Osseointegration, OI)을 저해하지만 임상 신호는 상충(OR 5.1 vs 무관 코호트)하고, 발치와 국소 스타틴은 동물에선 일관되게 양성이나 인체에선 Degala 2018 (10 mg, Gelfoam, n=30)

- `statin-bone-healing-implant-osseointegration-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: > - **왜 상충하나 (분기점)**: 용량(10 mg vs 1 mg), 전달체(Gelfoam 단독 vs 천천히 흡수되는 이종골 (Xenograft)에 식염수 단순 혼합), 결과지표(방사선 gray-level vs 생검 조직형태계측 (Histomorphometry)), 검정력 (n=9, NB/TV 95% CI −8.7~+18.4)이 모두 다르다.
  - ▸ 출발(`statin-bone-healing-implant-osseointegration-overview`) 세줄: 6편(서사적 리뷰 3편·동물 체계적 문헌고찰 1편·인체 분할구강 RCT 2편)이 스타틴 (Statin)과 치과 골치유를 두 축 — 고지혈증 (Hyperlipidemia)이라는 숙주 위험, 국소 스타틴이라는 치유 보조 치료 — 에서 다룬다. 고지혈증은 전임상·리뷰에서 골유착 (Osseointegration, OI)을 저해하지만 임상 신호는 상충(OR 5.1 vs 무관 코호트)하고, 발치와 국소 스타틴은 동물에선 일관되게 양성이나 인체에선 Degala 2018 (10 mg, Gelfoam, n=30)

- `statin-bone-healing-implant-osseointegration-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: 고지혈증은 전임상·리뷰에서 골유착 (Osseointegration, OI)을 저해하지만 임상 신호는 상충(OR 5.1 vs 무관 코호트)하고, 발치와 국소 스타틴은 동물에선 일관되게 양성이나 인체에선 Degala 2018 (10 mg, Gelfoam, n=30) 양성 vs Katanec 2026 (1 mg, 이종골 혼합, n=9) 음성으로 갈린다.
  - ▸ 출발(`statin-bone-healing-implant-osseointegration-overview`) 세줄: 6편(서사적 리뷰 3편·동물 체계적 문헌고찰 1편·인체 분할구강 RCT 2편)이 스타틴 (Statin)과 치과 골치유를 두 축 — 고지혈증 (Hyperlipidemia)이라는 숙주 위험, 국소 스타틴이라는 치유 보조 치료 — 에서 다룬다. 고지혈증은 전임상·리뷰에서 골유착 (Osseointegration, OI)을 저해하지만 임상 신호는 상충(OR 5.1 vs 무관 코호트)하고, 발치와 국소 스타틴은 동물에선 일관되게 양성이나 인체에선 Degala 2018 (10 mg, Gelfoam, n=30)

- `bundle-bone-structural-vulnerability-gap-grafting-evidence-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: > - **이득-합병증 상충(Zaki 2021, SR+MA, 20 RCT, 848명/916부위)**: 골대체재(bone substitute material, BSM) 이식은 수평 협측골 흡수 감소(MD -0.52 mm)와 심미점수 개선(MD +1.49)에 유리하나 실패율 차이는 없고(RR 0.92), 전체 합병증은 증가 신호(RR 3.50, 확실성 낮음)를 보여 “보존 이득 vs 합병증” 균형 판단이 필요.
  - ▸ 출발(`bundle-bone-structural-vulnerability-gap-grafting-evidence-overview`) 세줄: 보유 위키 근거를 종합한 다발골(bundle bone) 취약성과 즉시식립(immediate implant placement, IIP) 협측 간극 이식 개요: Araújo & Lindhe의 2단계 흡수(다발골 소실→외표면 파골 흡수)와 IIP 동물 연구는 초기 골결합에도 협측 치조정 이동·접촉 소실이 발생함을 보여주며, Ulm 2021은 협측 다발골-피질판 융합 및 교소골 부재라는 구조적 취약성을 제시한다. Araújo 2019(서술 리뷰)는 IIP가 치조제 감소를 막지 못하며 이식이 보완책이 될 

- `bundle-bone-structural-vulnerability-gap-grafting-evidence-overview` [overviews] (SOFT→ulm-2022-bundle-bone-perforation-socket-healing, 'whereas' · 반면(대조))
  - **근거 문장**: [[bone-regeneration/ridge-preservation/ulm-2022-bundle-bone-perforation-socket-healing]] (technical note + single case, `case-report`) proposes a structural explanation for anterior maxillary sites: the labial bundle bone may be fused with the external cortical plate with **no retroalveolar trabecular compartment**, whereas palatal/lingual aspects retain trabecular bone between bundle bone and cor
  - ▸ 출발(`bundle-bone-structural-vulnerability-gap-grafting-evidence-overview`) 세줄: 보유 위키 근거를 종합한 다발골(bundle bone) 취약성과 즉시식립(immediate implant placement, IIP) 협측 간극 이식 개요: Araújo & Lindhe의 2단계 흡수(다발골 소실→외표면 파골 흡수)와 IIP 동물 연구는 초기 골결합에도 협측 치조정 이동·접촉 소실이 발생함을 보여주며, Ulm 2021은 협측 다발골-피질판 융합 및 교소골 부재라는 구조적 취약성을 제시한다. Araújo 2019(서술 리뷰)는 IIP가 치조제 감소를 막지 못하며 이식이 보완책이 될 
  - ▸ 대상(`ulm-2022-bundle-bone-perforation-socket-healing`) 세줄: 빈 의대 기술보고·단일증례(2022) — 전치부 발치 후 협측 치조제가 구개측보다 더 많이 흡수되는 이유를 구조 해부학으로 최초 설명. 핵심: **협측 다발골 (bundle bone, 치조골 고유층)은 치조돌기 외측 피질판과 융합** — 그 사이 교소골 공간 없음. 구개측/설측은 다발골과 피질판 사이에 후방 치조 교소골("retroalveolar bone")이 항상 존재하여 골수 혈관·줄기세포 자원 보유. 임상 술식 제안: 구개측/설측 다발골에 <1 mm 버로 6-10개 천공(간격 2-3 mm, 

- `clear-aligner-safety-periodontal-tmj-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: > - 생물막·미생물: CAT의 단기 치주 이점은 접근성에 따른 효과로 보는 것이 맞고, 미생물 SR(Tabone 2026)은 충치 위험 이점을 보고하지만 Invisalign이 우위가 아니었다는 상충 연구도 있다. 브랜드별 생물막 차이는 in vitro에서 나타났다(Pasaoglu-Bozkurt 2024). [확인]
  - ▸ 출발(`clear-aligner-safety-periodontal-tmj-overview`) 세줄: 이 하위 종합은 모체 투명교정 종합의 안전성, 치주, 저작근 절을 담는다: 뿌리와 치조골 안전성, 치주·구강위생 근거, 저작근·TMJ·이갈이. 뿌리 흡수는 풀링된 CBCT 근거에서 미미하고 한 RCT에서 FA와 차이가 없으며, 치조골 위험은 예측된 이동 벡터와 발치 프로토콜을 따른다. 치주 이점은 단기적이고 작으며, 저작근과 TMJ 효과는 일시적이고 대체로 중립이다. 실제 관리 대상은 부착물 주변 면과 발치 프로토콜이다.

- `clear-aligner-safety-periodontal-tmj-overview` [overviews] (HIGH-far→tabone-2026-clear-aligner-oral-microbiome-sr, 'contradict' · 반박·충돌)
  - **근거 문장**: As an adjunct, consumer probiotics reduced aligner biofilm (CFU + EPS) short-term ([[orthodontics/clear-aligner/thakur-2026-probiotics-clear-aligner-biofilm-rct]], crossover RCT n=20), but this is preliminary (label-only verification, no mechanical-cleaning comparator). The mechanism behind CAT's plaque/gingival advantage is now partly characterized at the microbiome level: the first SR unifying m
  - ▸ 출발(`clear-aligner-safety-periodontal-tmj-overview`) 세줄: 이 하위 종합은 모체 투명교정 종합의 안전성, 치주, 저작근 절을 담는다: 뿌리와 치조골 안전성, 치주·구강위생 근거, 저작근·TMJ·이갈이. 뿌리 흡수는 풀링된 CBCT 근거에서 미미하고 한 RCT에서 FA와 차이가 없으며, 치조골 위험은 예측된 이동 벡터와 발치 프로토콜을 따른다. 치주 이점은 단기적이고 작으며, 저작근과 TMJ 효과는 일시적이고 대체로 중립이다. 실제 관리 대상은 부착물 주변 면과 발치 프로토콜이다.

- `clear-aligner-safety-periodontal-tmj-overview` [overviews] (AMBIG→thakur-2026-probiotics-clear-aligner-biofilm-rct, 'contradict' · 반박·충돌)
  - **근거 문장**: As an adjunct, consumer probiotics reduced aligner biofilm (CFU + EPS) short-term ([[orthodontics/clear-aligner/thakur-2026-probiotics-clear-aligner-biofilm-rct]], crossover RCT n=20), but this is preliminary (label-only verification, no mechanical-cleaning comparator). The mechanism behind CAT's plaque/gingival advantage is now partly characterized at the microbiome level: the first SR unifying m
  - ▸ 출발(`clear-aligner-safety-periodontal-tmj-overview`) 세줄: 이 하위 종합은 모체 투명교정 종합의 안전성, 치주, 저작근 절을 담는다: 뿌리와 치조골 안전성, 치주·구강위생 근거, 저작근·TMJ·이갈이. 뿌리 흡수는 풀링된 CBCT 근거에서 미미하고 한 RCT에서 FA와 차이가 없으며, 치조골 위험은 예측된 이동 벡터와 발치 프로토콜을 따른다. 치주 이점은 단기적이고 작으며, 저작근과 TMJ 효과는 일시적이고 대체로 중립이다. 실제 관리 대상은 부착물 주변 면과 발치 프로토콜이다.

- `esthetic-zone-implant-depth-position-to-emergence-transfer-overview` [overviews] (HIGH-no-target, 'Contradict' · 반박·충돌)
  - **근거 문장**: ## Contradictions and Cautions
  - ▸ 출발(`esthetic-zone-implant-depth-position-to-emergence-transfer-overview`) 세줄: 심미부 골수준 임플란트 (Bone-Level implant, BL)의 치관-치근 깊이 (coronoapical depth)라는 수술 변수 하나를 23편으로 추적한 종합 — 그 대가는 생물학(연조직 수직높이 (Supracrestal Tissue Height, STH)·변연골), 보철(좁은 출현각 (Emergence Angle, EA)·오목 윤곽의 공간), 전달(컨디셔닝된 출현윤곽을 최종 인상으로 옮기기) 세 단계에서 각각 치러진다. 순설 위치가 먼저이고 깊이가 이를 보상한다: 협측 견부는 구개측보다

- `socket-shield-technique-overview` [overviews] (SOFT→attia-2020-immediate-implant-placement-esthetic-zone, 'disagree' · 불일치)
  - **근거 문장**: [[immediate-implant/socket-shield/attia-2020-immediate-implant-placement-esthetic-zone]] — qualitative SR of 3 RCTs (Ain Shams Dent J 2020; no DOI). All three favoured SST on crestal bone loss, labial plate thickness, PES and soft-tissue volume, but the review reports no effect sizes, sample sizes, follow-up or survival, and its risk-of-bias figure disagrees with its text. It adds direction only, 
  - ▸ 출발(`socket-shield-technique-overview`) 세줄: 소켓실드 전용 위키 페이지 27개 + 초록 수준 4편(미인제스트) — 소켓실드 기법(Socket Shield Technique, SST): 즉시식립 시 협측 치근 조각("실드")을 남겨 다발골(bundle bone)과 치주인대(PDL) 혈류를 보존함으로써 발치 후 협측골 흡수에 대응. SR+MA+RCT가 통상 즉시식립 대비 협측 골판·핑크 심미 보존 우월로 수렴(Oliva 2023 SR: 협측골 흡수(BBPR) 0.32 vs 1.05 mm, 변연골소실(MBL) 0.39 vs 1.00 mm, 핑크심
  - ▸ 대상(`attia-2020-immediate-implant-placement-esthetic-zone`) 세줄: 체계적 고찰 (PubMed-Medline·Cochrane, 2010~2019.1.25 검색; 746편 선별 후 RCT 3편 포함: Bramanti 2018, Bissar 2017, Ali 2016/2018): 심미부 즉시식립에서 부분치아발거술 (Partial Extraction Therapy, PET; 소켓실드, Socket Shield) vs 기존 즉시식립 비교. RCT 3편 모두에서 시험군이 대조군 대비 치조정 골소실·순측골판 두께·수직/수평 골 수준·순측 치조정 높이 (Bissar 2017의

- `non-surgical-periodontal-therapy-overview` [overviews] (HIGH-no-target, '반박' · 반박)
  - **근거 문장**: > - **CHX 대안·착색 완화**: 칫솔질 병행 상황에서 CPC는 CHX와 동등(Windhorst 2025 SR+MA, 14 RCT), 착색 유의 적음; CHX+ADS는 효능 비손상으로 착색 유의 감소(Van Swaaij 2019 SR+MA) — "착색 없으면 효과 없다" 통념 반박; 착색 우려 환자엔 CPC(칫솔질) 또는 CHX+ADS(비칫솔질) 선택. [확인]
  - ▸ 출발(`non-surgical-periodontal-therapy-overview`) 세줄: 치주 비수술 치료 42편 종합: SRP는 만성 치주염 1차 치료로 강력 권고(Smiley 2015 ADA), PPD 1-2mm 감소·CAL 0.5-1mm 획득; 전신 항생제 보조는 매우 낮은 확실성·임상 이득 미미로 routine 금지(Cochrane 2020, 45 RCT). NSPT는 구강 밖 선택적 항염증 효과가 있음 — CRP·IL-6·수축기혈압 감소하나 지질 프로필은 변화 없음(Meng 2024 SR+MA, 21 RCT); GBT는 환자 편의성 우수하나 임상 결과는 전통 SRD와 동등(Y

- `non-surgical-periodontal-therapy-overview` [overviews] (HIGH-no-target, '반박' · 반박)
  - **근거 문장**: **결론**: CHX+ADS는 수술 후 창상 보호 기간에 효능을 유지하면서 착색을 유의하게 줄임 — "착색이 없으면 효과도 없다"는 통념 반박. 착색 우려로 CHX 순응도가 낮을 환자에게 CHX+ADS 복합 제제 우선 권고.
  - ▸ 출발(`non-surgical-periodontal-therapy-overview`) 세줄: 치주 비수술 치료 42편 종합: SRP는 만성 치주염 1차 치료로 강력 권고(Smiley 2015 ADA), PPD 1-2mm 감소·CAL 0.5-1mm 획득; 전신 항생제 보조는 매우 낮은 확실성·임상 이득 미미로 routine 금지(Cochrane 2020, 45 RCT). NSPT는 구강 밖 선택적 항염증 효과가 있음 — CRP·IL-6·수축기혈압 감소하나 지질 프로필은 변화 없음(Meng 2024 SR+MA, 21 RCT); GBT는 환자 편의성 우수하나 임상 결과는 전통 SRD와 동등(Y

- `zirconia-types-clinical-selection` [overviews] (HIGH-no-target, '반박' · 반박)
  - **근거 문장**: **오판 패턴**: "유약이 매끄러워서 마모 적다" — Shah 2024 + Steiner 2024 반박. 유약 아래 표면이 거칠면 마모가 크고, 연마 단독이 가장 적다. [확인]
  - ▸ 출발(`zirconia-types-clinical-selection`) 세줄: 치과용 지르코니아 grade 선택 5축 sub-overview: 이트리아 함량 ↑ = 투명도 ↑·강도 ↓(실측 3Y 1133 vs 5Y 562 MPa, Hergeröder 2022; UHTZ는 5Y 수준 강도로 보고, Ban 2023); grade × 적응증 매트릭스 — 후방부 FPD/고하중 → 3Y-TZP, 전치부 단관 → 5Y-PSZ/multilayer, 전치부 단교 → 4Y-PSZ. grade별 제조사 권장 최소 교합면 두께 확보(공통 1.5 mm를 입증한 보유 논문 없음); 대합치 마모는 

- `gbr-barrier-membrane-exposure-axis` [overviews] (HIGH-no-target, '뒤집' · 뒤집음)
  - **근거 문장**: > - 축2(막 구성): 콜라겐 막 이중층은 단일층 대비 이득 없음(Choi 2017); 골이식 + 흡수성 막은 자연치유 대비 수평 −2.19mm·수직 −1.72mm 흡수 감소(Troiano 2018 SR+MA+TSA — **단, 이 논문은 위키에서 Canullo 2021 네트워크 메타분석 (Network Meta-Analysis, NMA)에 의해 supersede 표시됨**; 방향은 뒤집히지 않고 재료 순위가 추가된 것).
  - ▸ 출발(`gbr-barrier-membrane-exposure-axis`) 세줄: GBR 차폐막 17편을 "막노출(membrane exposure)"이라는 공통 실패 모드 중심으로 4축(재료·가교, 막 구성, 판막·절개, 티타늄메쉬 맞춤화)으로 통합 — 노출은 막 브랜드보다 연조직·판막 관리가 좌우한다. 화학가교막은 비가교막 대비 노출 ~30% 더 많고 골이득은 없으며(Wessing 2018 SR+MA), 판막 절개 위치·각화치은 폭이 노출을 예측하고(Park 2007 전향), 판막 거상 자체가 각화치은 3.21 mm 손실을 초래하며(Lee 2018 SR+MA), 노출 시 e-

- `cracked-tooth-syndrome-overview` [overviews] (HIGH-no-target, '뒤집' · 뒤집음)
  - **근거 문장**: > - **긴장 (tension)**: Wongkornchaowalit의 "onlay/composite = 실패 예측인자"는 Cluster 4의 보존적 간접수복 우위 (Wang 2025 RCT 인레이 > 크라운, Gavriil 2025 onlay > crown) 및 Malentacca 직접 레진 피개 94.1%와 충돌 — 단 후향·초록만·효과크기 미공개·적응증 교란 (confounding by indication) 가능성으로 Cluster 4 권고를 뒤집기엔 부족; **근관치료 균열치에서는 onlay default를 재고할 신호**로만 취급.
  - ▸ 출발(`cracked-tooth-syndrome-overview`) 세줄: 40편 종합: CTS는 종방향 파절 5-type(craze line → fractured cusp → cracked tooth → split tooth → VRF) 중 incomplete fracture 항목 — ESE Patel 2025 합의문이 표준 용어 확정 및 "CTS" 라벨 폐기 권고; 진단은 multi-modal framework 필수(정량 정확도: 투조 특이도 53.6%, 현미경 특이도 93%, QLF κ 0.66–0.74, AI AUC 0.82). 핵심 tension: Kaur 20

- `high-insertion-torque-primary-stability-crestal-bone-overview` [overviews] (HIGH-no-target, 'refut' · 반증)
  - **근거 문장**: Lemos's pooled null is absence of evidence rather than evidence of absence — RR 0.51 (95% CI 0.06–4.06) and MBL MD 0.15 mm (95% CI −0.14–0.44) across only 6 studies, averaging populations whose effect sign is opposite; critically, **all human primary studies held — the three above plus Khayat 2011 (up to 176 Ncm, 1-y MBL null), added 2026-09-30 with Manfredini 2025 and Nascimento 2024 — classified
  - ▸ 출발(`high-insertion-torque-primary-stability-crestal-bone-overview`) 세줄: 고삽입토크(IT) 5편은 서로 어긋나 보이지만 — Trisi 2011(양 분할구강 조직학, 40개, 110 vs 10 Ncm), Marconcini 2018(RCT, 치유부위 단일 116개, 3년), Aldahlawi 2018(후향, NobelActive 113개), Faot 2019(전향, 위축 무치악 하악 세경 ø2.9mm 62개, 1년), Lemos 2020(SR+MA, 6편/651개) — IT를 *투여한 용량*이 아니라 *저항한 골을 읽은 값*으로 보면 정합적으로 풀린다. 2026-07-1

- `penicillin-allergy-dental-antibiotic-overview` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: 5. **The sinus-lift allergy recommendation is internally contradictory in the wiki** (ciprofloxacin per SEI 2022 vs clindamycin per Díaz 2025), and neither rests on outcome data in penicillin-allergic sinus-lift patients. A paper measuring infection outcomes by agent in this subgroup would resolve a real chairside question.
  - ▸ 출발(`penicillin-allergy-dental-antibiotic-overview`) 세줄: 위키 17편(합의문 2·체계적문헌고찰+메타분석 3·체계적문헌고찰 3·내러티브리뷰 3·후향/단면 미생물·약물역학 자료 4)을 종합: 치과에서 페니실린 알레르기 환자의 실제 1차 문제는 알레르기가 아니라 **알레르기 라벨**이다 — 인구의 약 10%가 보유하나 자가보고 라벨의 80–99%는 검사에서 부정되며, 그 라벨이 촉발하는 반사적 대체 처방이 더 큰 위해가 되었다. 오래 가르쳐온 두 수치가 바뀌었다: 페니실린–세팔로스포린 교차반응은 전체 0.7%·확진 페니실린 알레르기에서 3%로 과거 8–10%

- `tmj-functional-anatomy-structure-role-failure-overview` [overviews] (HIGH-no-target, 'Contradict' · 반박·충돌)
  - **근거 문장**: ## Contradictions and tensions
  - ▸ 출발(`tmj-functional-anatomy-structure-role-failure-overview`) 세줄: TMJ 시상단면 표준 도식을 구조별로 — 하악와/관절융기·과두·원판(전방대/중간대/후방대)·이중판대·외측익돌근·관절낭과 인대 — 역할·정상·이상 소견·이후 병리 순으로 정리한 25개 페이지 종합(2026-12-02 해부·천공 15편 + 기존 후방조직·영상·골관절염 10편). 핵심은 TMJ 병리를 **부착의 문제**로 읽는 것이다 — 원판은 무신경이고 자기 두꺼운 테두리와 측부인대로 과두 11:30–12:30에 앉아 있으며, 후방조직은 제동장치가 되기엔 너무 무르지만(<1 MPa) 통증원이자 위유사

- `tmj-functional-anatomy-structure-role-failure-overview` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: - **SLPM–disc insertion**: Christo 0/10 vs Matsunaga 40/40, with Antonopoulou and Ok in between. Unresolved; recorded as `contradicts` edges. Alqhtani's null MRI association suggests the disagreement may matter less clinically than anatomically.
  - ▸ 출발(`tmj-functional-anatomy-structure-role-failure-overview`) 세줄: TMJ 시상단면 표준 도식을 구조별로 — 하악와/관절융기·과두·원판(전방대/중간대/후방대)·이중판대·외측익돌근·관절낭과 인대 — 역할·정상·이상 소견·이후 병리 순으로 정리한 25개 페이지 종합(2026-12-02 해부·천공 15편 + 기존 후방조직·영상·골관절염 10편). 핵심은 TMJ 병리를 **부착의 문제**로 읽는 것이다 — 원판은 무신경이고 자기 두꺼운 테두리와 측부인대로 과두 11:30–12:30에 앉아 있으며, 후방조직은 제동장치가 되기엔 너무 무르지만(<1 MPa) 통증원이자 위유사

- `early-implant-failure-risk-prevention-overview` [overviews] (HIGH-far→nyland-2024-risk-factors-for-early-dental, 'contradict' · 반박·충돌)
  - **근거 문장**: **What it unsettled:** the direction of several classic risk factors is now contested within our own corpus. [[implants/survival/carr-2019-early-implant-failure-associated-patient]] found no systemic/medication signal, [[implants/survival/basson-2023-correlates-of-early-dental]] found PPI/IBD significant only univariately, [[implants/survival/tattan-2021-surgery-start-time-and-early]] found surger
  - ▸ 출발(`early-implant-failure-risk-prevention-overview`) 세줄: 조기 임플란트 실패(Early Implant Failure, EIF; 보철 로딩 전 골유착 실패) 42편 통합: 발생률은 낮지만(임플란트 단위 ≈1~4%; Yari 코호트 n=1,323) 다변량 사건 — 흡연이 가장 일관된 가변 위험인자(풀링 교차비(Odds Ratio, OR) 2.59, Fan SR+MA 59,246개; 다변량 보정 후 유의, Yari OR 1.84·Uesugi OR 2.92; 단 Nyland 2024·Wåhlberg 2025에선 비유의); **삽입 토크는 U자형** — 저토크 

- `early-implant-failure-risk-prevention-overview` [overviews] (AMBIG→tattan-2021-surgery-start-time-and-early, 'contradict' · 반박·충돌)
  - **근거 문장**: **What it unsettled:** the direction of several classic risk factors is now contested within our own corpus. [[implants/survival/carr-2019-early-implant-failure-associated-patient]] found no systemic/medication signal, [[implants/survival/basson-2023-correlates-of-early-dental]] found PPI/IBD significant only univariately, [[implants/survival/tattan-2021-surgery-start-time-and-early]] found surger
  - ▸ 출발(`early-implant-failure-risk-prevention-overview`) 세줄: 조기 임플란트 실패(Early Implant Failure, EIF; 보철 로딩 전 골유착 실패) 42편 통합: 발생률은 낮지만(임플란트 단위 ≈1~4%; Yari 코호트 n=1,323) 다변량 사건 — 흡연이 가장 일관된 가변 위험인자(풀링 교차비(Odds Ratio, OR) 2.59, Fan SR+MA 59,246개; 다변량 보정 후 유의, Yari OR 1.84·Uesugi OR 2.92; 단 Nyland 2024·Wåhlberg 2025에선 비유의); **삽입 토크는 U자형** — 저토크 

- `early-implant-failure-risk-prevention-overview` [overviews] (AMBIG→basson-2023-correlates-of-early-dental, 'contradict' · 반박·충돌)
  - **근거 문장**: **What it unsettled:** the direction of several classic risk factors is now contested within our own corpus. [[implants/survival/carr-2019-early-implant-failure-associated-patient]] found no systemic/medication signal, [[implants/survival/basson-2023-correlates-of-early-dental]] found PPI/IBD significant only univariately, [[implants/survival/tattan-2021-surgery-start-time-and-early]] found surger
  - ▸ 출발(`early-implant-failure-risk-prevention-overview`) 세줄: 조기 임플란트 실패(Early Implant Failure, EIF; 보철 로딩 전 골유착 실패) 42편 통합: 발생률은 낮지만(임플란트 단위 ≈1~4%; Yari 코호트 n=1,323) 다변량 사건 — 흡연이 가장 일관된 가변 위험인자(풀링 교차비(Odds Ratio, OR) 2.59, Fan SR+MA 59,246개; 다변량 보정 후 유의, Yari OR 1.84·Uesugi OR 2.92; 단 Nyland 2024·Wåhlberg 2025에선 비유의); **삽입 토크는 U자형** — 저토크 

- `early-implant-failure-risk-prevention-overview` [overviews] (AMBIG→carr-2019-early-implant-failure-associated-patient, 'contradict' · 반박·충돌)
  - **근거 문장**: **What it unsettled:** the direction of several classic risk factors is now contested within our own corpus. [[implants/survival/carr-2019-early-implant-failure-associated-patient]] found no systemic/medication signal, [[implants/survival/basson-2023-correlates-of-early-dental]] found PPI/IBD significant only univariately, [[implants/survival/tattan-2021-surgery-start-time-and-early]] found surger
  - ▸ 출발(`early-implant-failure-risk-prevention-overview`) 세줄: 조기 임플란트 실패(Early Implant Failure, EIF; 보철 로딩 전 골유착 실패) 42편 통합: 발생률은 낮지만(임플란트 단위 ≈1~4%; Yari 코호트 n=1,323) 다변량 사건 — 흡연이 가장 일관된 가변 위험인자(풀링 교차비(Odds Ratio, OR) 2.59, Fan SR+MA 59,246개; 다변량 보정 후 유의, Yari OR 1.84·Uesugi OR 2.92; 단 Nyland 2024·Wåhlberg 2025에선 비유의); **삽입 토크는 U자형** — 저토크 

- `early-implant-failure-risk-prevention-overview` [overviews] (HIGH-no-target, 'Contradict' · 반박·충돌)
  - **근거 문장**: - **Contradictory directions are unresolved, not synthesised.** Carr 2019 (no systemic/medication risk, n=8,540), Basson 2023 (medications univariate only), Tattan 2021 (surgery time NS), Nyland 2024 (older age protective), and Grigoras 2024 (equal maxilla–mandible, female predominance) each conflict with one or more held pages. What is needed is not another single-centre cohort but a **harmonised
  - ▸ 출발(`early-implant-failure-risk-prevention-overview`) 세줄: 조기 임플란트 실패(Early Implant Failure, EIF; 보철 로딩 전 골유착 실패) 42편 통합: 발생률은 낮지만(임플란트 단위 ≈1~4%; Yari 코호트 n=1,323) 다변량 사건 — 흡연이 가장 일관된 가변 위험인자(풀링 교차비(Odds Ratio, OR) 2.59, Fan SR+MA 59,246개; 다변량 보정 후 유의, Yari OR 1.84·Uesugi OR 2.92; 단 Nyland 2024·Wåhlberg 2025에선 비유의); **삽입 토크는 U자형** — 저토크 

- `early-implant-failure-risk-prevention-overview` [overviews] (HIGH-no-target, '반박' · 반박)
  - **근거 문장**: **Q5.** 같은 오버뷰를 읽은 동료가 "임플란트 조기 실패는 전신질환·약물 때문이고, 상악이 항상 하악보다 위험하다"고 단정합니다. 이 오버뷰의 최신 근거(2026 배치)에 비추어 이 주장을 반박 또는 수정하세요. *(근거: Carr 2019 + Nyland 2024 + Grigoras 2024 + Scoffier 2026 — 방향 불일치)*
  - ▸ 출발(`early-implant-failure-risk-prevention-overview`) 세줄: 조기 임플란트 실패(Early Implant Failure, EIF; 보철 로딩 전 골유착 실패) 42편 통합: 발생률은 낮지만(임플란트 단위 ≈1~4%; Yari 코호트 n=1,323) 다변량 사건 — 흡연이 가장 일관된 가변 위험인자(풀링 교차비(Odds Ratio, OR) 2.59, Fan SR+MA 59,246개; 다변량 보정 후 유의, Yari OR 1.84·Uesugi OR 2.92; 단 Nyland 2024·Wåhlberg 2025에선 비유의); **삽입 토크는 U자형** — 저토크 

- `supracrestal-tissue-attachment-dimensions-crown-lengthening-overview` [overviews] (HIGH-no-target, 'Contradict' · 반박·충돌)
  - **근거 문장**: ## 7. Contradictions and caveats
  - ▸ 출발(`supracrestal-tissue-attachment-dimensions-crown-lengthening-overview`) 세줄: 치아 쪽 초치조상부 조직부착 (Supracrestal Tissue Attachment, STA; 옛 생물학적 폭경) 11편 종합 — 치수, 침범 판단 기준(변연-치조정 거리), 외과적 치관연장술 후 재형성. 성분값은 측정법에 따라 갈린다 (조직학 BW 1.91–2.04 mm, 메타분석 2.15–2.30 mm, 디지털 2.05 mm, 임상 bone-sounding 1.13 mm). 그러나 치은변연→치조정 전체 높이는 약 2.7–3.3 mm로 수렴하며, 개인·부위 변이(0.02–6.73 mm; 하악·

- `clear-aligner-attachments-overview` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: The held evidence answers two different questions, and conflating them produces an apparent contradiction.
  - ▸ 출발(`clear-aligner-attachments-overview`) 세줄: 투명교정 어태치먼트(Composite Attachment) 근거를 종합 — 어태치먼트 전용 6편(SR 2·SR+MA 1·단일모델 FEA 2·split-mouth RCT 1)에 정출·회전 정확도·레진/보철물 접착·FEA 기전·어태치먼트 주위 탈회·스캔 정확도 관련 보조 7편을 더했다. 일관된 신호는 어태치먼트의 **존재**가 이동 발현과 유지력을 높이고 정출의 전제조건이라는 것이며, **종류**(최적화형 vs 재래형)는 임상 정확도 우위가 없고 둘 다 계획 이동량에 못 미친다. 일반 vs 벌크필 플

- `implant-surface-comparison` [overviews] (HIGH-no-target, '뒤집' · 뒤집음)
  - **근거 문장**: > **모범답안**: **수정해야 한다.** 이 오버뷰는 2026-08 근거 갱신으로 HA/TCP 코팅에 대한 우호적 서술을 **뒤집었다**: Damerau 2021(대형동물 15편 SR+MA)에서 이미 거친(rough) 비코팅 티타늄 대비 TCP/HA 코팅은 BIC 유의 우위 없음이 확인됐고, HA는 오히려 14일차에 BIC가 유의하게 낮았다(−6.94%p, p=0.001). "작은 표본 단일 연구가 큰 표본 메타분석에 뒤집힌 사례"로 명시돼 있다. 단, Mg 코팅(Alenezi 2026, BIC 유의 향상)과 Ag 코팅은 전임상에서 여전히 가능성이 있으나 인체 RCT 없음.
  - ▸ 출발(`implant-surface-comparison`) 세줄: 임플란트 표면처리 15편 + 5편 횡단인용 종합 매트릭스: SLA/SA = 임상 표준(8년 생존 94.8%, Kim 2020 n=96); 친수성(CA/SLActive) = D3/D4 골에서 stability dip 제거, 절대 ISQ 상승은 아님(CA 5.2년 97.3%, MBL 0.074 mm, Kim 2022 n=258); UV 광기능화(UV-PF) = 위축골·복잡증례 1순위(ISQ +21.9, 7년 100% 성공, Hirota 2020 전향적). 표면처리의 핵심 기전은 친수성이 아니라 탄화수

- `socket-preservation-arp-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: > - **PRGF ARP RCT — 심미부 신생골 + 조기 연조직 이득 (Anitua 2026, n=46)**: 전치부 ARP에서 혈소판 풍부 성장인자 (Plasma Rich in Growth Factors, PRGF) vs 자연치유 12주 비교 — 신생골 형성 48.7% vs 36.1%, p=0.024; 3일 통증·3/5/7일 연조직 치유 모두 PRGF 우월(p<0.05). PRGF 클래스(BTI 시스템)는 L-PRF와 제조 프로토콜 달라 직접 교환 불가; Alavi 2024 L-PRF null 결과와 상충되는 것처럼 보이나 **제조방식 차이와 관찰 시점(12주 vs 장기 차원) 차이**로 설명 가능.
  - ▸ 출발(`socket-preservation-arp-overview`) 세줄: 다편 종합 — 발치와 보존술(Alveolar Ridge Preservation, ARP)은 발치 후 치조제 손실을 줄이지만 없애지는 못함(무처치 시 수평 ~50%·수직 30–40% 손실; 다발골(bundle bone) 소실은 필연적이며 즉시식립 단독으로도 막지 못함). 소켓 해부(ST 분류·골오목 깊이/각도·소켓 무결성)가 이식재 선택보다 강한 예후 예측인자; 콜라겐 플러그+PRP는 높이만 보존·폭경 불충분; 이종골(DBBM/Bio-Oss Collagen) ± PRF 추가로 폭경 개선(Kollat

- `patient-recall-retention-overview` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: The wiki holds two findings that look contradictory and are not:
  - ▸ 출발(`patient-recall-retention-overview`) 세줄: 25편 종합(치주·임플란트주위 유지관리 + 예약 내원 + 행동변화) — "구환 리콜"을 3층 운영 시스템으로 재정의: ① 누구를 언제 부를지 ② 예약된 방문이 실제로 일어나게 하는 법 ③ 애초에 왜 다시 오는지. ①은 인구에 따라 갈린다: 저위험 성인에서 6개월 정기 스케일링(Lamont 2018, 치은염 SMD −0.01)도, 6개월 검진 간격(Fee 2020, 24개월·위험도 기반 vs 6개월 4년 추적 시 우식·출혈·OHIP-14 차이 없음)도 이점이 없다는 **음성 결론이 이 페이지에서 가

- `failed-implant-removal-sinus-retrieval-overview` [overviews] (SOFT→khawaja-2009-ian-implant-removal-nerve-injury-cases, 'whereas' · 반면(대조))
  - **근거 문장**: A third retrieval context sits beside the first two: removing an otherwise successful implant because it is injuring the inferior alveolar nerve. Here the variable that matters is neither technique nor timing of displacement but **hours since injury**. In a 4-case series ([[oral-surgery/nerve-injury/khawaja-2009-ian-implant-removal-nerve-injury-cases]]), removal at 18 h and 36 h was followed by ne
  - ▸ 출발(`failed-implant-removal-sinus-retrieval-overview`) 세줄: (2026-12 갱신: 핵심 5편 + 신경손상 시 제거·열제거 임계값·파절 고정체·전악 구제·감염 상악동 이식재 13편 추가) 일반 실패 임플란트 제거 기법 선택(Shenoy 2025 scoping review 388편, Solderer 2019 narrative review 34편)과 상악동 변위 제거 시나리오(An 2017 술식, Lee 2024 후향 코호트 13명/14건, Mahmood Hashemi 2024 케이스 시리즈 39명·25년) 5편을 종합. 일반 실패 임플란트 제거에서는 역토크 
  - ▸ 대상(`khawaja-2009-ian-implant-removal-nerve-injury-cases`) 세줄: 하악 임플란트 식립 후 하치조신경(IAN) 손상 4례의 후향적 증례 시리즈 (King's College Hospital; 제거 시점: 18시간~4일). 36시간 이내 제거(18 h, 36 h)한 2례는 거의 완전한 감각 회복, 2일·4일 후 제거한 2례는 영구적 완전 무감각과 기능 문제가 지속됐다. IAN 손상 의심 즉시 36시간 이내 임플란트 제거가 임상적 핵심 개입 시점이며, 코르티코스테로이드·고용량 NSAID 병용이 회복에 도움이 될 수 있다.

- `failed-implant-removal-sinus-retrieval-overview` [overviews] (AMBIG→shavit-2014-inferior-alveolar-nerve-injuries-implant-placement-diagnosis-treatment-sr, 'whereas' · 반면(대조))
  - **근거 문장**: A third retrieval context sits beside the first two: removing an otherwise successful implant because it is injuring the inferior alveolar nerve. Here the variable that matters is neither technique nor timing of displacement but **hours since injury**. In a 4-case series ([[oral-surgery/nerve-injury/khawaja-2009-ian-implant-removal-nerve-injury-cases]]), removal at 18 h and 36 h was followed by ne
  - ▸ 출발(`failed-implant-removal-sinus-retrieval-overview`) 세줄: (2026-12 갱신: 핵심 5편 + 신경손상 시 제거·열제거 임계값·파절 고정체·전악 구제·감염 상악동 이식재 13편 추가) 일반 실패 임플란트 제거 기법 선택(Shenoy 2025 scoping review 388편, Solderer 2019 narrative review 34편)과 상악동 변위 제거 시나리오(An 2017 술식, Lee 2024 후향 코호트 13명/14건, Mahmood Hashemi 2024 케이스 시리즈 39명·25년) 5편을 종합. 일반 실패 임플란트 제거에서는 역토크 

- `failed-implant-removal-sinus-retrieval-overview` [overviews] (AMBIG→misch-2010-mandibular-nerve-neurosensory-implant-management, 'whereas' · 반면(대조))
  - **근거 문장**: A third retrieval context sits beside the first two: removing an otherwise successful implant because it is injuring the inferior alveolar nerve. Here the variable that matters is neither technique nor timing of displacement but **hours since injury**. In a 4-case series ([[oral-surgery/nerve-injury/khawaja-2009-ian-implant-removal-nerve-injury-cases]]), removal at 18 h and 36 h was followed by ne
  - ▸ 출발(`failed-implant-removal-sinus-retrieval-overview`) 세줄: (2026-12 갱신: 핵심 5편 + 신경손상 시 제거·열제거 임계값·파절 고정체·전악 구제·감염 상악동 이식재 13편 추가) 일반 실패 임플란트 제거 기법 선택(Shenoy 2025 scoping review 388편, Solderer 2019 narrative review 34편)과 상악동 변위 제거 시나리오(An 2017 술식, Lee 2024 후향 코호트 13명/14건, Mahmood Hashemi 2024 케이스 시리즈 39명·25년) 5편을 종합. 일반 실패 임플란트 제거에서는 역토크 

- `failed-implant-removal-sinus-retrieval-overview` [overviews] (AMBIG→baskaran-2024-implant-retrieval-inferior-alveolar-nerve-paresthesia-case-report, 'whereas' · 반면(대조))
  - **근거 문장**: A third retrieval context sits beside the first two: removing an otherwise successful implant because it is injuring the inferior alveolar nerve. Here the variable that matters is neither technique nor timing of displacement but **hours since injury**. In a 4-case series ([[oral-surgery/nerve-injury/khawaja-2009-ian-implant-removal-nerve-injury-cases]]), removal at 18 h and 36 h was followed by ne
  - ▸ 출발(`failed-implant-removal-sinus-retrieval-overview`) 세줄: (2026-12 갱신: 핵심 5편 + 신경손상 시 제거·열제거 임계값·파절 고정체·전악 구제·감염 상악동 이식재 13편 추가) 일반 실패 임플란트 제거 기법 선택(Shenoy 2025 scoping review 388편, Solderer 2019 narrative review 34편)과 상악동 변위 제거 시나리오(An 2017 술식, Lee 2024 후향 코호트 13명/14건, Mahmood Hashemi 2024 케이스 시리즈 39명·25년) 5편을 종합. 일반 실패 임플란트 제거에서는 역토크 

- `sinus-lift-perforation-risk-anatomy-overview` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: - **What drives mucosal thickening — odontogenic and periodontal sources.** Mucosal thickening (MT) is overwhelmingly a marker of adjacent tooth/periodontal disease rather than a primary sinus disorder, which reframes it as a preoperative *risk-stratification* finding rather than a contraindication. Maska 2017 (retrospective CBCT, n=29, mean follow-up 3.3 yr) found 93.1% of sinuses had MT (65.5% s
  - ▸ 출발(`sinus-lift-perforation-risk-anatomy-overview`) 세줄: 이 하위 종합은 모체 측방창 상악동 거상 종합의 해부·행동 위험 절을 담는다: 중격, 점막 두께, 측벽, 바닥과 치조능 높이, 막 낭종, 후상치조동맥(PSAA), 흡연. 중격과 막 낭종이 가장 강한 해부 예측인자이고, 흡연이 가장 강한 교정 가능 인자다. 치조능 높이와 막 두께는 명확한 cutoff 없이 단계적 위험을 더한다. 가장 생산적인 술 전 판독은 중격의 유무와 위치이며, 다음은 측벽 두께, 골 높이, 막 낭종, PSAA 위치다.

- `drug-anticoagulant-antiplatelet-perioperative-overview` [overviews] (HIGH-no-target, '뒤집' · 뒤집음)
  - **근거 문장**: > - **[2026-12] DOAC 반대 신호 — Mahé 2025 (PRADCO, 프랑스 25개 기관, n=523, 30일 추적)**: DOAC **유지**군 출혈이 VKA 유지군의 약 3배(15.97 vs 5.92건/100인-월, P=.003; 보정 OR 3.13), DOAC **단기 중단**(중앙값 2일, 마지막 복용 ≤ 시술 전날 아침)은 VKA 유지와 비슷(6.25 vs 5.92, P=.746). 혈전색전증 0건, 대출혈 0건. Dou 2025(DOAC < VKA)와 **방향이 반대**다. 중단군 32명·출혈 2명이라 신뢰구간이 넓어(OR 1.15, 0.23–5.80) 기본값을 뒤집을 힘은 없지만, **임플란트·골수술·다수 발치에서 DOAC 단기 중단은 근거 있는 선택지**로 격상된다(처방의 합의
  - ▸ 출발(`drug-anticoagulant-antiplatelet-perioperative-overview`) 세줄: 항응고제(anticoagulant)·항혈소판제(antiplatelet)·헤파린(heparin) 59편 통합: 단순 치과 처치 시 중단 불필요 — 혈전색전증(뇌졸중·심근경색·스텐트 혈전증) 위험 > 치과 출혈 위험; 브리징 요법(Bridging Therapy)은 출혈만 증가(Moldovan 2023, ACCP 2022 강한 권고); 비타민K 길항제(Vitamin K Antagonist, VKA) INR ≤3.5 지속(SECIB 2024는 INR >3·다수 발치 시 처방의 연락), 직접경구항응고제(D

- `drug-anticoagulant-antiplatelet-perioperative-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: | [2026-12] DOAC 유지 출혈 > VKA 유지 (OR 3.13); DOAC 단기 중단 ≈ VKA 유지 — Dou 2025와 상충 | 낮음 (전향 관찰 n=523, 조기 종료, 중단군 n=32) | Mahé 2025 |
  - ▸ 출발(`drug-anticoagulant-antiplatelet-perioperative-overview`) 세줄: 항응고제(anticoagulant)·항혈소판제(antiplatelet)·헤파린(heparin) 59편 통합: 단순 치과 처치 시 중단 불필요 — 혈전색전증(뇌졸중·심근경색·스텐트 혈전증) 위험 > 치과 출혈 위험; 브리징 요법(Bridging Therapy)은 출혈만 증가(Moldovan 2023, ACCP 2022 강한 권고); 비타민K 길항제(Vitamin K Antagonist, VKA) INR ≤3.5 지속(SECIB 2024는 INR >3·다수 발치 시 처방의 연락), 직접경구항응고제(D

- `osseodensification-clinical-scenarios-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: - **임상 ↔ 전임상 상충**: 임상 pooling은 densification에 유리하나, **전임상 모델(양·돼지·쥐)은 BIC·골통합 이득을 보이지 않는다.**
  - ▸ 출발(`osseodensification-clinical-scenarios-overview`) 세줄: 이 하위 종합은 모체 골밀도화 종합의 4개 적용 시나리오를 담는다: 상악동저 보강, 좁은 치조능, 저밀도골, 즉시식립. 시나리오별 근거 강도가 다르다. 상악동저 경치조골 적용은 근거가 가장 좋지만 낮은 잔존 골에서 천공 위험이 뚜렷하고, 좁은 능선은 골밀도를 제외하면 이득이 취약하며, 저밀도골은 토크는 확실히 오르나 ISQ는 일관되지 않다. 즉시식립은 보유한 OD 단독 합성이 없고, 철회된 HaeNaem CW-OD 연구는 인용하지 않는다.

- `autogenous-bone-graft-donor-site-selection-overview` [overviews] (HIGH-no-target, '대비되는' · 대비)
  - **근거 문장**: > - **장골능(ICG)은 "열등"이 아니라 "최후 수단"**: Sethi 2020(173명·190그래프트·869임플란트·최장 23년)는 95%±2.7% 장기 생존을 보고 — 대형 결손에서 구강내로 불충분할 때 여전히 유효한 옵션. 공여부 합병증도 혈청종(seroma)뿐, 보행장애·감각이상은 언급 자체가 없음(McKenna 2022의 "합병증 흔함" 서술과 대비되는 저이환 코호트).
  - ▸ 출발(`autogenous-bone-graft-donor-site-selection-overview`) 세줄: 자가골이식 **공여부** 선택(재료 선택과는 다른 축) 9편 종합 — 구강내 공여부가 전 추적시점에서 장골능(구외)보다 임플란트 생존율 우수(24개월 98.2% vs 85.9%, p<0.001, 단 연구 1편 제외 후 값; McKenna 2022 SR+MA), 자가골 vs 동종골 블록은 전체적으로 동등(96.23% vs 97.66% NS, Donkiewicz 2021 SR). 장골능(ICG)은 구강내로 부족한 대형 결손의 최후수단으로 여전히 유효(Sethi 2020, 25년·869임플란트, 생존 

- `masticatory-performance-measurement-overview` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: The wrinkle worth remembering: **responsiveness is declared in scope but never synthesised per family**, and the two-coloured-wax section contradicts itself on measurement error. So even the best available appraisal cannot tell you the smallest change that matters.
  - ▸ 출발(`masticatory-performance-measurement-overview`) 세줄: 저작성능에는 **표준 검사가 없다** — 40편 계측 SR 은 껌 혼합능 계열이 가장 일관된다고 보면서도 표준 검사 부재를 결론내고, PROM 19종 SR 은 모든 측정특성을 충족하는 도구가 없으며 측정오차는 한 번도 검증된 적이 없다고 밝힌다. 이 이질성은 학술적 문제가 아니라 **유병률 4.3–61.7% (I²=100%)** 라는 결과로 드러나고, 서로 다른 보철 재료를 비교한 두 중재 연구가 **단위가 다른 "저작효율"** (아몬드 분쇄 MP% vs 색혼합 % + VAS) 을 보고하기 때문에

- `drug-mronj-antiresorptive-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: **치료적 휴약 (이미 MRONJ가 생긴 경우, Kim 2025)** — 근거가 상충한다. 지지: 국내 후향연구(54명)에서 긴 휴약(중앙값 9개월)이 수술 후 예후 호전과 연관, 13편 메타분석 완치율 85% 대 56.4%. 반대: 일본의 대규모 후향연구에서 60–180일 휴약이 수술 결과를 개선하지 않음. 재개는 수술 후 최소 6–8주 뒤; 고위험(암, 매우 높은 임박 골절위험)은 연조직 피개 확인 후 곧 재개, 골절위험이 낮은 골다공증은 병변 소실까지 연장 고려; **데노수맙 연기는 예정일에서 3개월 이내**(마지막 주사 후 최대 9개월).
  - ▸ 출발(`drug-mronj-antiresorptive-overview`) 세줄: 약물관련악골괴사(Medication-Related Osteonecrosis of the Jaw, MRONJ) 26편 통합: 예방 1차 전략은 항흡수제 시작 전 치과 클리어런스(Baghalipour 2025 4단계 프레임워크); 데노수맙(Denosumab) 위험은 누적 용량 의존 — 유방암 골전이 코호트 ≥32회 시 MRONJ 31.2%(Yokoo 2025 ROC AUC 0.83); 발치력 OR 4.40; 미국구강악안면외과학회(AAOMS) 2022는 수술 치료를 전 병기로 확대, 약물 중단(drug

- `drug-mronj-antiresorptive-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: | 치료적 휴약의 효과는 상충 (국내 54명·13편 메타분석 지지 vs 일본 후향연구 무익) | 상충 (후향 근거) | Kim 2025 인용 |
  - ▸ 출발(`drug-mronj-antiresorptive-overview`) 세줄: 약물관련악골괴사(Medication-Related Osteonecrosis of the Jaw, MRONJ) 26편 통합: 예방 1차 전략은 항흡수제 시작 전 치과 클리어런스(Baghalipour 2025 4단계 프레임워크); 데노수맙(Denosumab) 위험은 누적 용량 의존 — 유방암 골전이 코호트 ≥32회 시 MRONJ 31.2%(Yokoo 2025 ROC AUC 0.83); 발치력 OR 4.40; 미국구강악안면외과학회(AAOMS) 2022는 수술 치료를 전 병기로 확대, 약물 중단(drug

- `peri-implantitis-management-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: > - **재건 수술 섹션 확장 — Su 2026 (서술 리뷰)**: 이종골 (Xenogenic Bone Substitute) 이 자가골·비-GBR 대비 방사선 골이득에서 유리하다는 방향은 Ramanauskaite 2026 리뷰(서방출 골대체재 > 자가골)와 일치하나, Su가 함께 주장한 염증 감소 이득은 근거가 상충 — Ramanauskaite 2026은 재건 보조술의 임상 염증 해소 이득이 불명확하다고 보고, Hakkers 2026·Soldini 2025 RCT도 BoP·SoP·질환 해소율에 군간 차이가 없었다; 티타늄 부식/이온방출이 국소 염증을 악화시킨다는 기전 추가, CBCT를 결손 형태 진단의 표준으로 제시, 생분해성 마그네슘 막·3D 프린팅 티타늄 메쉬를 차세대 재료 후보로 소개.
  - ▸ 출발(`peri-implantitis-management-overview`) 세줄: 임플란트주위염(Peri-implantitis) 26+편 종합 — 병인/면역병리(Smeets 2014·Galarraga-Vinueza 2020·Cafferata 2025·Kotsakis 2025 티타늄 exposome)·역학(Diaz 2022 SR+MA: 환자 단위 19.5%)·비외과/점막염 관리·외과 제염·임플란토플라스티 술식 선택·GBR 재건·보철 MBL 레버·수술위치/보철/해부 위험축. 단일 표면제염 프로토콜 우위 없음(Baima 2022, 16 RCT); 절제형 외과 시 티타늄 브러시 (Ti

- `peri-implantitis-management-overview` [overviews] (HIGH-far→clementini-2026-evaluation-of-the-adjunctive-use, 'contradict' · 반박·충돌)
  - **근거 문장**: No single non-surgical adjunct dominates: systemic antibiotics rank highest for bone outcomes in a network meta-analysis but the EFP S3 guideline recommends against routine use, and the top-ranked mucositis adjunct (probiotics) is not statistically significant (Bai 2024). A 2026 meta-analysis of 22 RCTs found no bone-level benefit of adjunctive antibiotics, contradicting Bai on that outcome ([[imp
  - ▸ 출발(`peri-implantitis-management-overview`) 세줄: 임플란트주위염(Peri-implantitis) 26+편 종합 — 병인/면역병리(Smeets 2014·Galarraga-Vinueza 2020·Cafferata 2025·Kotsakis 2025 티타늄 exposome)·역학(Diaz 2022 SR+MA: 환자 단위 19.5%)·비외과/점막염 관리·외과 제염·임플란토플라스티 술식 선택·GBR 재건·보철 MBL 레버·수술위치/보철/해부 위험축. 단일 표면제염 프로토콜 우위 없음(Baima 2022, 16 RCT); 절제형 외과 시 티타늄 브러시 (Ti

- `peri-implantitis-management-overview` [overviews] (AMBIG→moreira-2026-air-polishing-versus-ultrasonic-instrumentation, 'contradict' · 반박·충돌)
  - **근거 문장**: No single non-surgical adjunct dominates: systemic antibiotics rank highest for bone outcomes in a network meta-analysis but the EFP S3 guideline recommends against routine use, and the top-ranked mucositis adjunct (probiotics) is not statistically significant (Bai 2024). A 2026 meta-analysis of 22 RCTs found no bone-level benefit of adjunctive antibiotics, contradicting Bai on that outcome ([[imp
  - ▸ 출발(`peri-implantitis-management-overview`) 세줄: 임플란트주위염(Peri-implantitis) 26+편 종합 — 병인/면역병리(Smeets 2014·Galarraga-Vinueza 2020·Cafferata 2025·Kotsakis 2025 티타늄 exposome)·역학(Diaz 2022 SR+MA: 환자 단위 19.5%)·비외과/점막염 관리·외과 제염·임플란토플라스티 술식 선택·GBR 재건·보철 MBL 레버·수술위치/보철/해부 위험축. 단일 표면제염 프로토콜 우위 없음(Baima 2022, 16 RCT); 절제형 외과 시 티타늄 브러시 (Ti

- `odontogenic-maxillary-sinusitis-overview` [overviews] (SOFT→kim-2019-definition-management-odontogenic-maxillary, 'However, the' · 그러나(단서))
  - **근거 문장**: - **Only one controlled comparison exists, and it is not against FESS.** Gang 2021 compares catheter irrigation with Caldwell-Luc after cyst enucleation. Early morbidity was lower (pain, fever, swelling), with equal cure and CT clearance. This fits the Caldwell-Luc morbidity profile listed in [[oral-medicine/odontogenic-sinusitis/kim-2019-definition-management-odontogenic-maxillary]] (postoperativ
  - ▸ 출발(`odontogenic-maxillary-sinusitis-overview`) 세줄: 치성 상악동염(Odontogenic Maxillary Sinusitis, OMS) 28편 종합: OMS는 과소진단(만성 상악동염의 30–40%, 단측 혼탁의 45–72%가 치성)되고 있으며 현재는 약 55%가 의인성(임플란트·발치·상악동거상술), 45%가 치성 병변(De Corso 2022); 이중확인 진단(부비동 영상 + 치성 원인)이 필수이고 치주골소실이 치근단병소보다 점막비후의 강한 예측인자(OR 2.2, Bisla 2022). 항생제 단독 실패; 치과적 감염원 제거(근관치료·발치·치주처치·
  - ▸ 대상(`kim-2019-definition-management-odontogenic-maxillary`) 세줄: 서울대 김승민 2019년 내러티브 리뷰 — 치성 상악동염(OMS)의 해부학적 기반·원인·다균종/생물막 미생물학·영상 진단·외과적 관리(CLP·FESS·MESS) 종합 정리. OMS는 만성 상악동염의 30–40% 차지(과거 인용 10–12%보다 훨씬 높음); 치근-상악동저 평균 거리 1.97 mm; 구치부가 전체 OMS의 47.68%; 세균 생물막이 만성 비부비동염 표본의 70%에서 검출. 세 가지 수술법 비교(CLP는 술후 상악동낭종 발생; FESS는 기능 보존하나 치성 원인 해결 불완전; MES

- `zirconia-antagonist-enamel-wear-overview` [overviews] (HIGH-no-target, '뒤집' · 뒤집음)
  - **근거 문장**: > - **단, "자연치보다 덜 마모시킨다"는 과장이다.** 임상 근거는 자연치-자연치 접촉보다 **약간 더 많음**을 가리킨다 — 임상시험 네트워크 메타분석 (Network Meta-Analysis, NMA) Mao 2024 (7편·크라운 261개, ≤24개월, 초록만): 자연치 대비 평균 수직 손실 **+40.1 µm [22.2; 58.0]**; Flores-Ferreyra 2025 SR+NMA (RCT 10편, 초록만, 수치 없음)도 금속-도재 > 글레이즈·연마 지르코니아 > 자연치 방향; Bömicke 2025 (5년) 77 vs 54 μm; Solá-Ruíz 2020 SR+MA (AMSTAR-2 high, Shah 2024 경유)도 시간 경과에 따라 마모 증가 (최대 6.13 μm/월). **반대 
  - ▸ 출발(`zirconia-antagonist-enamel-wear-overview`) 세줄: 지르코니아 대합치 법랑질 마모를 측정·검토한 위키 페이지 19편 (SR 4, 임상 6, in vitro 7, 서술적 리뷰 2)과 거칠기 대리지표 4편 종합 — 대합치 마모를 결정하는 것은 지르코니아의 경도가 아니라 접촉 표면의 거칠기다. 연마된 단일체 지르코니아는 장석계·전장 도재보다, 그리고 in vitro 6편 중 5편에서 글레이즈 지르코니아보다 대합치를 덜 마모시킨다 (Park 2014: 1.11 vs 3.07 mm³). 그러나 임상적으로는 대체로 자연치-자연치보다 약간 더 마모시키고 (Ma

- `zirconia-antagonist-enamel-wear-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: > - **미해결**: 등급별 마모 차이는 상충하는 소규모 RCT 2편뿐 (재현 필요), 장기 (≥5년) 대규모 RCT 없음, 임상 연구 간 측정 지표 (평균 vs 최대 깊이) 불일치로 절대값 비교 불가.
  - ▸ 출발(`zirconia-antagonist-enamel-wear-overview`) 세줄: 지르코니아 대합치 법랑질 마모를 측정·검토한 위키 페이지 19편 (SR 4, 임상 6, in vitro 7, 서술적 리뷰 2)과 거칠기 대리지표 4편 종합 — 대합치 마모를 결정하는 것은 지르코니아의 경도가 아니라 접촉 표면의 거칠기다. 연마된 단일체 지르코니아는 장석계·전장 도재보다, 그리고 in vitro 6편 중 5편에서 글레이즈 지르코니아보다 대합치를 덜 마모시킨다 (Park 2014: 1.11 vs 3.07 mm³). 그러나 임상적으로는 대체로 자연치-자연치보다 약간 더 마모시키고 (Ma

- `zirconia-antagonist-enamel-wear-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: 연마된 단일체 지르코니아는 장석계·전장 도재보다, 그리고 in vitro 6편 중 5편에서 글레이즈 지르코니아보다 대합치를 덜 마모시킨다 (Park 2014: 1.11 vs 3.07 mm³). 그러나 임상적으로는 대체로 자연치-자연치보다 약간 더 마모시키고 (Mao 2024 임상 NMA: 자연치 대비 +40.1 µm; Bömicke 2025 5년 77 vs 54 μm; 반대로 Woraganjanaboon 2025 2년 RCT는 연마 5Y-TZP가 자연치와 차이 없음), 리튬 디실리케이트보다 덜 마모시키지 않으며 (Mao 2024: LDS +5.0 µm, 자연치와 차이 없음; León Velastegui 2022), 동일 연마 조건의 등급 비교 소규모 임상시험 2편은 상충하며 (Hussein 2026: 그라디
  - ▸ 출발(`zirconia-antagonist-enamel-wear-overview`) 세줄: 지르코니아 대합치 법랑질 마모를 측정·검토한 위키 페이지 19편 (SR 4, 임상 6, in vitro 7, 서술적 리뷰 2)과 거칠기 대리지표 4편 종합 — 대합치 마모를 결정하는 것은 지르코니아의 경도가 아니라 접촉 표면의 거칠기다. 연마된 단일체 지르코니아는 장석계·전장 도재보다, 그리고 in vitro 6편 중 5편에서 글레이즈 지르코니아보다 대합치를 덜 마모시킨다 (Park 2014: 1.11 vs 3.07 mm³). 그러나 임상적으로는 대체로 자연치-자연치보다 약간 더 마모시키고 (Ma

- `zirconia-antagonist-enamel-wear-overview` [overviews] (HIGH-no-target, 'Contradict' · 반박·충돌)
  - **근거 문장**: 3. **Polished vs glazed zirconia** — strongly supported in vitro, not confirmed clinically (see the Contradictions section).
  - ▸ 출발(`zirconia-antagonist-enamel-wear-overview`) 세줄: 지르코니아 대합치 법랑질 마모를 측정·검토한 위키 페이지 19편 (SR 4, 임상 6, in vitro 7, 서술적 리뷰 2)과 거칠기 대리지표 4편 종합 — 대합치 마모를 결정하는 것은 지르코니아의 경도가 아니라 접촉 표면의 거칠기다. 연마된 단일체 지르코니아는 장석계·전장 도재보다, 그리고 in vitro 6편 중 5편에서 글레이즈 지르코니아보다 대합치를 덜 마모시킨다 (Park 2014: 1.11 vs 3.07 mm³). 그러나 임상적으로는 대체로 자연치-자연치보다 약간 더 마모시키고 (Ma

- `zirconia-antagonist-enamel-wear-overview` [overviews] (HIGH-far→khan-2026-3y-vs-5y-zirconia-antagonist-enamel-wear-pilot-rct, 'contradict' · 반박·충돌)
  - **근거 문장**: | [[dental-materials/zirconia/khan-2026-3y-vs-5y-zirconia-antagonist-enamel-wear-pilot-rct]] | rct (pilot, split-mouth), n=11, 1 year — **abstract only** | Polished 3Y (Lava Plus) vs 5Y (Lava Esthetic) molar crowns, same EVE Diacera polish, natural-enamel control | Both > enamel–enamel (P<.001); 3Y ≈ 5Y for antagonist wear (P=.582) and crown wear (P=.64). Abstract CIs (−12.17 to 21.94) span zero d
  - ▸ 출발(`zirconia-antagonist-enamel-wear-overview`) 세줄: 지르코니아 대합치 법랑질 마모를 측정·검토한 위키 페이지 19편 (SR 4, 임상 6, in vitro 7, 서술적 리뷰 2)과 거칠기 대리지표 4편 종합 — 대합치 마모를 결정하는 것은 지르코니아의 경도가 아니라 접촉 표면의 거칠기다. 연마된 단일체 지르코니아는 장석계·전장 도재보다, 그리고 in vitro 6편 중 5편에서 글레이즈 지르코니아보다 대합치를 덜 마모시킨다 (Park 2014: 1.11 vs 3.07 mm³). 그러나 임상적으로는 대체로 자연치-자연치보다 약간 더 마모시키고 (Ma

- `zirconia-antagonist-enamel-wear-overview` [overviews] (HIGH-no-target, 'Contradict' · 반박·충돌)
  - **근거 문장**: ## Contradictions and Their Resolution
  - ▸ 출발(`zirconia-antagonist-enamel-wear-overview`) 세줄: 지르코니아 대합치 법랑질 마모를 측정·검토한 위키 페이지 19편 (SR 4, 임상 6, in vitro 7, 서술적 리뷰 2)과 거칠기 대리지표 4편 종합 — 대합치 마모를 결정하는 것은 지르코니아의 경도가 아니라 접촉 표면의 거칠기다. 연마된 단일체 지르코니아는 장석계·전장 도재보다, 그리고 in vitro 6편 중 5편에서 글레이즈 지르코니아보다 대합치를 덜 마모시킨다 (Park 2014: 1.11 vs 3.07 mm³). 그러나 임상적으로는 대체로 자연치-자연치보다 약간 더 마모시키고 (Ma

- `direct-resin-restoration-adhesion-placement-overview` [overviews] (HIGH-no-target, 'refut' · 반증)
  - **근거 문장**: Bulk-fill and incremental placement are clinically equivalent through ≥24 months (9-RCT MA RR 0.82 NS; 12-RCT NMA no significant difference; umbrella review; Zailai 2025, Chaple-Gil 2026) — conditional on a conventional occlusal cover layer, since uncovered bulk-fills wear 2–4× a nanohybrid (Osiewicz 2022) — and the claim "low-shrinkage = clinically superior" is refuted by 21-RCT MA (Kruly 2018).
  - ▸ 출발(`direct-resin-restoration-adhesion-placement-overview`) 세줄: Cochrane SR·우산형 리뷰·SR+MA/NMA·대규모 RCT·독일 S3 가이드라인을 아우르는 직접 복합레진 수복의 두 축 종합; 갈림길은 EAR이냐 SE냐가 아니라 **법랑질에 인산을 대느냐**다(Hong 2021 SR+MA; Oza 2022 SE 단독 24개월 부적합; Peumans 2023 3년 RCT E&R≈SEE 동등) — 단 5–14년 RCT에서는 산부식 여부와 무관하게 유지율이 수렴하므로(Omoto 5년; Naupari-Villasante 7.5년 72.7–79.4% 유의차 없음;

- `direct-resin-restoration-adhesion-placement-overview` [overviews] (SOFT→tay-2003-dentin-adhesives-hydrophilic, 'disagree' · 불일치)
  - **근거 문장**: **Reading the disagreement**: Hong 2021 (general restorations) and Assis 2023 (NCCL) favor E&R; Doshi 2023 (NCCL, more recent search) finds no difference. The Oza 2022 RCT — which Doshi/Assis postdate — is the cleanest signal: **the one universal adhesive tested in pure SE mode (Clearfil Universal Bond Quick) was judged clinically unacceptable at 24 months on cervical lesions (87% survival)**, whi
  - ▸ 출발(`direct-resin-restoration-adhesion-placement-overview`) 세줄: Cochrane SR·우산형 리뷰·SR+MA/NMA·대규모 RCT·독일 S3 가이드라인을 아우르는 직접 복합레진 수복의 두 축 종합; 갈림길은 EAR이냐 SE냐가 아니라 **법랑질에 인산을 대느냐**다(Hong 2021 SR+MA; Oza 2022 SE 단독 24개월 부적합; Peumans 2023 3년 RCT E&R≈SEE 동등) — 단 5–14년 RCT에서는 산부식 여부와 무관하게 유지율이 수렴하므로(Omoto 5년; Naupari-Villasante 7.5년 72.7–79.4% 유의차 없음;
  - ▸ 대상(`tay-2003-dentin-adhesives-hydrophilic`) 세줄: 기초 서술 리뷰 (Tay & Pashley, J Can Dent Assoc 2003): 3단계 전부식 → 1단계 자가산부식으로 이어지는 접착제 단순화 각 단계가 친수성과 수분 투과성을 높이는 과정을 추적하며, 수포 형성, 술후 과민증, 혼성층 열화, 이중경화 부적합을 다룸. 단순화할수록 친수성 증가; 1단계 자가산부식이 가장 친수적이고 내구성 최저; 중합된 접착제막을 통해 상아질 수분이 투과해 수포(water blister)를 형성하고 혼성층 가수분해 열화를 촉진; 간편화된 산성 접착제는 이중경화

- `peri-implantitis-etiology-prevalence-risk-factors-overview` [overviews] (HIGH-no-target, 'Contradict' · 반박·충돌)
  - **근거 문장**: - **Contradicts** the conventional framing of diabetes as a major independent peri-implantitis risk factor — but the study was **underpowered** (observed ~50% peri-implantitis prevalence in both arms vs an 8% planning assumption) and a very high history-of-periodontitis rate in both groups (83% diabetic, 94% non-DM) likely confounded/masked any T2DM-specific effect
  - ▸ 출발(`peri-implantitis-etiology-prevalence-risk-factors-overview`) 세줄: 이 하위 종합은 모체 임플란트주위염 종합의 병인, 유병률, 보철 설계, 외과 위치 위험인자 절을 담는다. 임플란트주위염은 M1로 기운 대식세포 반응, 손상된 조절 T세포, 임플란트 유래 티타늄 입자 때문에 해소가 어려운 비가역적 다균성 골파괴 질환이며, 2017년 기준 환자 수준 유병률은 약 25%다. 교정 가능한 지렛대는 임플란트 브랜드나 표면이 아니라 식립과 수복(3D 위치, 간격, 깊이, 변연-골 거리, 플랫폼 스위칭, 지대주 높이)이다.

- `peri-implantitis-etiology-prevalence-risk-factors-overview` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: - **Implant macro-/micro-design, surface, and brand show no consistent superiority** for peri-implantitis resistance across comparative RCTs/cohorts (a few outlier signals: anodized/fluoride surface OR ~3.6–3.8 vs SLA; brand OR 3.5–3.7 in Derks 2016 — but not reproduced as a class effect). Clinically this **contradicts single-brand/single-surface marketing claims** and relocates the prevention lev
  - ▸ 출발(`peri-implantitis-etiology-prevalence-risk-factors-overview`) 세줄: 이 하위 종합은 모체 임플란트주위염 종합의 병인, 유병률, 보철 설계, 외과 위치 위험인자 절을 담는다. 임플란트주위염은 M1로 기운 대식세포 반응, 손상된 조절 T세포, 임플란트 유래 티타늄 입자 때문에 해소가 어려운 비가역적 다균성 골파괴 질환이며, 2017년 기준 환자 수준 유병률은 약 25%다. 교정 가능한 지렛대는 임플란트 브랜드나 표면이 아니라 식립과 수복(3D 위치, 간격, 깊이, 변연-골 거리, 플랫폼 스위칭, 지대주 높이)이다.

- `donor-site-free-minimally-invasive-root-coverage-overview` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: The only held long-term randomized substitute data (Tavelli 2025) come from authors with Geistlich Pharma (VCMX manufacturer) honoraria and grants, using a commercial rhPDGF-BB product. The largest pooled substitute analysis (Koppolu 2026) has no retrievable funding or conflict-of-interest statement and several internal numeric contradictions.
  - ▸ 출발(`donor-site-free-minimally-invasive-root-coverage-overview`) 세줄: 구개 결합조직이식 (Connective Tissue Graft, CTG)을 피하거나 대체하는 치근피개 논문 15편 종합(직접 근거 11편: SR+MA 3·RCT 5·동일 코호트 후향적 2·7술식 증례 1 + 맥락 인용 4편) — 핀홀 수술법 (Pinhole Surgical Technique, PST), 전정절개 골막하 터널 접근법 (VISTA), 이종 콜라겐 기질 (XCM), 돼지·동종 무세포 진피기질 (Acellular Dermal Matrix, ADM), 부피안정 콜라겐 기질 ± rhPDGF-

- `antithrombotic-seminar-evidence-check-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: > - **판정 집계**: 세미나 주장 23개 중 ✅ 일치 10 · ⚠️ 조건부/부분 일치 8 · ❌ 위키 근거와 상충 5 · ⚪ 위키에 근거 없음(검증 불가) 0. (2026-11-27 재판정 3회: 구강저 출혈 5편으로 C1 ⚠️→✅·C2 ⚪→⚠️; 길항제 7편으로 E2 ⚪→✅·E3 ⚪→⚠️·D3 ⚪→⚠️; PSAA SR+MA 1편으로 C5 ⚪→⚠️)
  - ▸ 출발(`antithrombotic-seminar-evidence-check-overview`) 세줄: 2026-11-26 임플란트 출혈 세미나 슬라이드 3장의 주장 23개를 위키 보유 논문 38편과 대조: 일치 10, 조건부 일치 7, 상충 5, 위키에 근거 없음 1. 상충은 약물 관리와 금기 규칙에 몰려 있다 — 항혈소판제 5–7일·항응고제 2–4일 루틴 중단, 와파린 중단 불가 시 헤파린 브리징 (Bridging Therapy), 혈우병·혈소판감소증의 임플란트 절대 금기 — 위키의 SR·코호트는 항혈전제 유지 + 국소 지혈(Moldovan 2023, Calcia 2021, Kim 2024, I

- `antithrombotic-seminar-evidence-check-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: > - **가장 큰 상충 ① 항혈전제 루틴 중단**: 세미나는 "내과의와 상의 후 수술 전 중단 필요, 항혈소판제 5(–7)일·항응고제 2–4일"을 제시하나, 위키의 SR·코호트는 **단순 발치·임플란트에서 중단하지 않고 국소 지혈**이 원칙이다 (Moldovan 2023, Calcia 2021 술후 출혈 RR 0.81 NS, Kim 2024·Izzetti 2024 DOAC 중단 이득 없음, Madrid 2009·Chahine 2019 임플란트도 동일). 협진은 맞고, *루틴 중단*이 틀리다.
  - ▸ 출발(`antithrombotic-seminar-evidence-check-overview`) 세줄: 2026-11-26 임플란트 출혈 세미나 슬라이드 3장의 주장 23개를 위키 보유 논문 38편과 대조: 일치 10, 조건부 일치 7, 상충 5, 위키에 근거 없음 1. 상충은 약물 관리와 금기 규칙에 몰려 있다 — 항혈소판제 5–7일·항응고제 2–4일 루틴 중단, 와파린 중단 불가 시 헤파린 브리징 (Bridging Therapy), 혈우병·혈소판감소증의 임플란트 절대 금기 — 위키의 SR·코호트는 항혈전제 유지 + 국소 지혈(Moldovan 2023, Calcia 2021, Kim 2024, I

- `antithrombotic-seminar-evidence-check-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: > - **가장 큰 상충 ② 헤파린 브리징 (Bridging Therapy)**: "와파린 중단이 안 되면 헤파린 bridging"은 위키에서 **출혈만 늘리고 혈전은 줄이지 못하는** 것으로 일관된다 (Moldovan 2023, Chahine 2019, Lu 2018, SECIB 2024).
  - ▸ 출발(`antithrombotic-seminar-evidence-check-overview`) 세줄: 2026-11-26 임플란트 출혈 세미나 슬라이드 3장의 주장 23개를 위키 보유 논문 38편과 대조: 일치 10, 조건부 일치 7, 상충 5, 위키에 근거 없음 1. 상충은 약물 관리와 금기 규칙에 몰려 있다 — 항혈소판제 5–7일·항응고제 2–4일 루틴 중단, 와파린 중단 불가 시 헤파린 브리징 (Bridging Therapy), 혈우병·혈소판감소증의 임플란트 절대 금기 — 위키의 SR·코호트는 항혈전제 유지 + 국소 지혈(Moldovan 2023, Calcia 2021, Kim 2024, I

- `antithrombotic-seminar-evidence-check-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: > - **상충 ③ 혈우병·혈소판감소증 = 임플란트 금기**: 위키는 **절대 금기가 아니라 혈액내과 협진 하 조건부 가능**이다 — 혈우병 SR(Kumar 2026)은 인자 30–50% 교정 + 트라넥삼산(Tranexamic Acid, TXA)으로 임플란트 가능, 하치조신경블록 (Inferior Alveolar Nerve Block, IANB)은 인자 교정 필수. 혈소판감소증은 간경변 맥락 자료뿐(혈소판 >16,000/mm³·INR <3이면 수혈 불필요, Medina 2018)이라 일차성 혈소판감소증 임플란트는 근거 공백.
  - ▸ 출발(`antithrombotic-seminar-evidence-check-overview`) 세줄: 2026-11-26 임플란트 출혈 세미나 슬라이드 3장의 주장 23개를 위키 보유 논문 38편과 대조: 일치 10, 조건부 일치 7, 상충 5, 위키에 근거 없음 1. 상충은 약물 관리와 금기 규칙에 몰려 있다 — 항혈소판제 5–7일·항응고제 2–4일 루틴 중단, 와파린 중단 불가 시 헤파린 브리징 (Bridging Therapy), 혈우병·혈소판감소증의 임플란트 절대 금기 — 위키의 SR·코호트는 항혈전제 유지 + 국소 지혈(Moldovan 2023, Calcia 2021, Kim 2024, I

- `antithrombotic-seminar-evidence-check-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: 2026-11-26 임플란트 출혈 세미나 슬라이드 3장의 주장 23개를 위키 보유 논문 38편과 대조: 일치 10, 조건부 일치 7, 상충 5, 위키에 근거 없음 1.
  - ▸ 출발(`antithrombotic-seminar-evidence-check-overview`) 세줄: 2026-11-26 임플란트 출혈 세미나 슬라이드 3장의 주장 23개를 위키 보유 논문 38편과 대조: 일치 10, 조건부 일치 7, 상충 5, 위키에 근거 없음 1. 상충은 약물 관리와 금기 규칙에 몰려 있다 — 항혈소판제 5–7일·항응고제 2–4일 루틴 중단, 와파린 중단 불가 시 헤파린 브리징 (Bridging Therapy), 혈우병·혈소판감소증의 임플란트 절대 금기 — 위키의 SR·코호트는 항혈전제 유지 + 국소 지혈(Moldovan 2023, Calcia 2021, Kim 2024, I

- `antithrombotic-seminar-evidence-check-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: 상충은 약물 관리와 금기 규칙에 몰려 있다 — 항혈소판제 5–7일·항응고제 2–4일 루틴 중단, 와파린 중단 불가 시 헤파린 브리징 (Bridging Therapy), 혈우병·혈소판감소증의 임플란트 절대 금기 — 위키의 SR·코호트는 항혈전제 유지 + 국소 지혈(Moldovan 2023, Calcia 2021, Kim 2024, Izzetti 2024, Chahine 2019), 출혈질환은 금기가 아닌 혈액내과 협진 대상(Kumar 2026, SECIB 2024)으로 본다.
  - ▸ 출발(`antithrombotic-seminar-evidence-check-overview`) 세줄: 2026-11-26 임플란트 출혈 세미나 슬라이드 3장의 주장 23개를 위키 보유 논문 38편과 대조: 일치 10, 조건부 일치 7, 상충 5, 위키에 근거 없음 1. 상충은 약물 관리와 금기 규칙에 몰려 있다 — 항혈소판제 5–7일·항응고제 2–4일 루틴 중단, 와파린 중단 불가 시 헤파린 브리징 (Bridging Therapy), 혈우병·혈소판감소증의 임플란트 절대 금기 — 위키의 SR·코호트는 항혈전제 유지 + 국소 지혈(Moldovan 2023, Calcia 2021, Kim 2024, I

- `antithrombotic-seminar-evidence-check-overview` [overviews] (HIGH-no-target, 'refut' · 반증)
  - **근거 문장**: - **Verdict key**: ✅ agrees with held evidence · ⚠️ agrees only under conditions the slide omits · ❌ conflicts with held evidence · ⚪ no held paper — neither confirmed nor refuted.
  - ▸ 출발(`antithrombotic-seminar-evidence-check-overview`) 세줄: 2026-11-26 임플란트 출혈 세미나 슬라이드 3장의 주장 23개를 위키 보유 논문 38편과 대조: 일치 10, 조건부 일치 7, 상충 5, 위키에 근거 없음 1. 상충은 약물 관리와 금기 규칙에 몰려 있다 — 항혈소판제 5–7일·항응고제 2–4일 루틴 중단, 와파린 중단 불가 시 헤파린 브리징 (Bridging Therapy), 혈우병·혈소판감소증의 임플란트 절대 금기 — 위키의 SR·코호트는 항혈전제 유지 + 국소 지혈(Moldovan 2023, Calcia 2021, Kim 2024, I

- `immediate-implant-evidence-survival-timing-infected-loading-overview` [overviews] (HIGH-no-target, '대비되는' · 대비)
  - **근거 문장**: > - **인구 수준 위험인자(Findler 2026, 후향적 국가 코호트, 임플란트 158,824개·환자 53,874명, 이스라엘)**: 동시 골이식 임플란트 45,715개의 임상 성공률 97.83%(실패 2.17%)로 전체 집단과 유사 — 골이식 자체가 실패를 높이지 않는 "안정화 가설" 지지. 그러나 **즉시식립은 독립 실패 위험인자**(실패 3.08% vs 조기/지연 2.07%, 오즈비(Odds Ratio, OR) 1.487, p<0.000), 실패의 70%가 1년 이내 발생; 남성(2.5% vs 1.9%)·상악(특히 상악 대구치 3.36%)·낮은 사회경제적 지위(Socioeconomic Status, SES; 3.07% vs 2.06%)도 위험 차원. RCT·SR의 "생존 무차이"에 대비되는 **실
  - ▸ 출발(`immediate-implant-evidence-survival-timing-infected-loading-overview`) 세줄: 즉시식립(Type 1)의 5개 결정축(생존·타이밍·감염소켓·부하/보철·환자체감)을 43개 근거 페이지로 종합한 허브: 생존율의 새 기준은 Gallucci 2026(PROSPERO 갱신 SR, 140편·10,456임플란트) — 9조합 가중생존율에서 Type 1A(즉시+즉시부하) 98.0%(검증됨) 대비 **Type 1B(즉시+조기부하) 91.6%(미검증)**로 손실률 약 4배 차이. 즉시 vs 지연 생존 차이는 좁혀졌으나 완전히 해소되지는 않음: García-Sánchez 2022(RCT 6편, R

- `immediate-implant-evidence-survival-timing-infected-loading-overview` [overviews] (HIGH-far→wang-2026-immediate-vs-delayed-implant-periodontitis-ma, 'contradict' · 반박·충돌)
  - **근거 문장**: | [[immediate-implant/infected-socket/wang-2026-immediate-vs-delayed-implant-periodontitis-ma]] | SR+MA, 9 RCTs, severe periodontitis with residual bone ≥4 mm, immediate vs delayed (abstract-only) | PD higher with immediate (MD 0.32, 95% CI 0.21–0.43); mSBI (MD 0.29) and mPLI (MD 0.61) called "superior" with unstated sign convention; esthetic score higher at 3/6/12 mo (MD 1.80/2.42/1.65; 6- and 12
  - ▸ 출발(`immediate-implant-evidence-survival-timing-infected-loading-overview`) 세줄: 즉시식립(Type 1)의 5개 결정축(생존·타이밍·감염소켓·부하/보철·환자체감)을 43개 근거 페이지로 종합한 허브: 생존율의 새 기준은 Gallucci 2026(PROSPERO 갱신 SR, 140편·10,456임플란트) — 9조합 가중생존율에서 Type 1A(즉시+즉시부하) 98.0%(검증됨) 대비 **Type 1B(즉시+조기부하) 91.6%(미검증)**로 손실률 약 4배 차이. 즉시 vs 지연 생존 차이는 좁혀졌으나 완전히 해소되지는 않음: García-Sánchez 2022(RCT 6편, R

- `immediate-implant-evidence-survival-timing-infected-loading-overview` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: Wang 2026 is the first comparative (immediate vs delayed) pooled synthesis restricted to periodontitis held in this wiki, and on paper it fills exactly the gap Li 2025 leaves (no comparator). In practice it cannot be read: the success-rate finding is internally contradictory and directionless, so it must **not** be used as evidence that immediate placement is better or worse for implant success in
  - ▸ 출발(`immediate-implant-evidence-survival-timing-infected-loading-overview`) 세줄: 즉시식립(Type 1)의 5개 결정축(생존·타이밍·감염소켓·부하/보철·환자체감)을 43개 근거 페이지로 종합한 허브: 생존율의 새 기준은 Gallucci 2026(PROSPERO 갱신 SR, 140편·10,456임플란트) — 9조합 가중생존율에서 Type 1A(즉시+즉시부하) 98.0%(검증됨) 대비 **Type 1B(즉시+조기부하) 91.6%(미검증)**로 손실률 약 4배 차이. 즉시 vs 지연 생존 차이는 좁혀졌으나 완전히 해소되지는 않음: García-Sánchez 2022(RCT 6편, R

- `immediate-implant-evidence-survival-timing-infected-loading-overview` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: Narrative synthesis (no new pooling; heterogeneous designs). Base (43 source pages; the breakdown below covers the core set, with later additions described in their sections): 1 NMA (Qian 2024 — anterior maxillary placement × loading), 10 SR/SR+MAs on survival, timing, and infected sockets (García-Sánchez, Patel, Cosyn 2019, Mello [superseded], Pommer, Lang [superseded], Gallucci 2026, Gallucci 20
  - ▸ 출발(`immediate-implant-evidence-survival-timing-infected-loading-overview`) 세줄: 즉시식립(Type 1)의 5개 결정축(생존·타이밍·감염소켓·부하/보철·환자체감)을 43개 근거 페이지로 종합한 허브: 생존율의 새 기준은 Gallucci 2026(PROSPERO 갱신 SR, 140편·10,456임플란트) — 9조합 가중생존율에서 Type 1A(즉시+즉시부하) 98.0%(검증됨) 대비 **Type 1B(즉시+조기부하) 91.6%(미검증)**로 손실률 약 4배 차이. 즉시 vs 지연 생존 차이는 좁혀졌으나 완전히 해소되지는 않음: García-Sánchez 2022(RCT 6편, R

- `immediate-implant-evidence-survival-timing-infected-loading-overview` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: 5. **Infected sockets**: permissible in experienced hands with atraumatic extraction + meticulous debridement + adequate primary stability, but there is **no standardized protocol** — treat as case-by-case, higher-caution. See the infected-sites decision overview. For **severe periodontitis**, there is no interpretable comparative timing evidence yet — Wang 2026's abstract is self-contradictory on
  - ▸ 출발(`immediate-implant-evidence-survival-timing-infected-loading-overview`) 세줄: 즉시식립(Type 1)의 5개 결정축(생존·타이밍·감염소켓·부하/보철·환자체감)을 43개 근거 페이지로 종합한 허브: 생존율의 새 기준은 Gallucci 2026(PROSPERO 갱신 SR, 140편·10,456임플란트) — 9조합 가중생존율에서 Type 1A(즉시+즉시부하) 98.0%(검증됨) 대비 **Type 1B(즉시+조기부하) 91.6%(미검증)**로 손실률 약 4배 차이. 즉시 vs 지연 생존 차이는 좁혀졌으나 완전히 해소되지는 않음: García-Sánchez 2022(RCT 6편, R

- `immediate-implant-evidence-survival-timing-infected-loading-overview` [overviews] (SOFT→cosyn-2019-immediate-vs-delayed-single-implant-sr-ma, 'disagree' · 불일치)
  - **근거 문장**: - [[immediate-implant/cosyn-2019-immediate-vs-delayed-single-implant-sr-ma]] — single-implant-only SR+MA: immediate 94.9% vs delayed 98.9% (RR 0.96, 0.93–0.99); RCT-only subgroup gives the same estimate, so the García-Sánchez disagreement is not explained by study design alone
  - ▸ 출발(`immediate-implant-evidence-survival-timing-infected-loading-overview`) 세줄: 즉시식립(Type 1)의 5개 결정축(생존·타이밍·감염소켓·부하/보철·환자체감)을 43개 근거 페이지로 종합한 허브: 생존율의 새 기준은 Gallucci 2026(PROSPERO 갱신 SR, 140편·10,456임플란트) — 9조합 가중생존율에서 Type 1A(즉시+즉시부하) 98.0%(검증됨) 대비 **Type 1B(즉시+조기부하) 91.6%(미검증)**로 손실률 약 4배 차이. 즉시 vs 지연 생존 차이는 좁혀졌으나 완전히 해소되지는 않음: García-Sánchez 2022(RCT 6편, R
  - ▸ 대상(`cosyn-2019-immediate-vs-delayed-single-implant-sr-ma`) 세줄: 체계적 문헌고찰+메타분석 (PRISMA; 2018년 5월까지 검색, 2,589개 제목): 무작위대조시험 (Randomized Controlled Trial, RCT) 3편과 비무작위대조연구 (Non-Randomized controlled Study, NRS) 5편, 종료 시점 단일 임플란트 473개(즉시식립 233, 지연식립 240; 추적 12~96개월). 한 RCT는 위험도가 불명확, 나머지는 모두 높음. 즉시식립 생존율(94.9%)이 지연식립(98.9%)보다 유의하게 낮음(실패율 5.1% vs

- `tmj-retrodiscal-tissue-disc-displacement-overview` [overviews] (HIGH-no-target, '뒤집' · 뒤집음)
  - **근거 문장**: 이 논문들은 교과서의 배역을 뒤집는다 — 주인공이던 관절원판 (articular disc)이 오히려 불활성 구획(무신경·무혈관·치밀 콜라겐·최고 글리코사미노글리칸 (GAG)·T2 최저 반응)이고, 후방조직은 변위를 저지하기엔 너무 무르지만(생리적 변형에서 영률 <1 MPa) 변위 후 하중 견디는 섬유연골로 재형성되고(FB2 전구 섬유아세포 + 혈관주위세포 유래 MC4 벽세포의 FGF2·BMP5 신호), 관절에서 유일하게 다양한 통각수용기 집단(비펩타이드성 ~20% + CGRP+ 75%)을 가지며, 환자에서 가장 먼저 정량 영상 변화를 보이는(후방조직 T2 34.4 → 반대측 37.8 → 환측 41.6 ms) 활성 구획이다.
  - ▸ 출발(`tmj-retrodiscal-tissue-disc-displacement-overview`) 세줄: 후방조직 (retrodiscal tissue, 이중판대 (bilaminar zone))을 인장 역학·부위별 생화학·단일세포 생물학·감각신경 분포·생체 정량 MRI의 5개 독립 축에서 다룬 논문 5편 종합으로, 기존 TMD/TMJ 오버뷰들이 관리 사다리 중심이라 비어 있던 **조직 축**을 채운다. 이 논문들은 교과서의 배역을 뒤집는다 — 주인공이던 관절원판 (articular disc)이 오히려 불활성 구획(무신경·무혈관·치밀 콜라겐·최고 글리코사미노글리칸 (GAG)·T2 최저 반응)이고, 후방조

- `bicortical-fixation-posterior-maxilla` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: Bhave 2023 (split-mouth prospective, 15 patients, 42 implants, OSFE-based bicortical, mean RBH ~11 mm) found significantly higher ISQ at all timepoints: 3-month bicortical ISQ 71.1 ± 3.37 vs unicortical 65.7 ± 3.13 (p<0.001). Crestal bone loss was equivalent at 3 months (~0.08–0.09 mm, p>0.05), with no sinus complications. This ISQ advantage contradicts the Hsu 2016 and Lombardi 2024 findings of n
  - ▸ 출발(`bicortical-fixation-posterior-maxilla`) 세줄: 13편 종합 (체외 3편, 유한요소분석 (FEA) 4편, 무작위대조시험 (RCT) 2편, 전향 2편, 후향 2편): 쌍겹질 고정 (Bicortical Fixation) — 위축 후방 상악에서 골이식 없이 상악동저 피질골을 이차 지지점으로 활용. 쌍겹질 고정은 취소골 변형률을 3.3–3.4배 감소 (Zheng 2025 FEA); 임상에서 삽입토크 (IT)는 예측하나 임플란트 안정성 지수 (ISQ)는 예측 불가 (Lombardi 2024); 6 mm 임플란트 생존율 100% vs 단겹질 51.85% 

- `pregnancy-dental-radiation-staff-patient-overview` [overviews] (HIGH-no-target, 'Contradict' · 반박·충돌)
  - **근거 문장**: ## Contradictions and Tensions
  - ▸ 출발(`pregnancy-dental-radiation-staff-patient-overview`) 세줄: 임신과 치과 방사선에 관한 위키 보유 문서 17건(태아 선량·역치 5편, 직업피폭·방호 7편, 환자 차폐 지침 2편, 국내 법령 3건)을 임신 직원과 임신 환자 양쪽에서 종합. 태아 조직반응 역치는 50–100 mGy부터인데, 한국 차폐 치과 환경의 직원 연간 선량은 0.13–0.18 mSv, 구내촬영 1회 태아 선량은 약 6–7 µGy로 각각 수백 배, 1만 배 이상 떨어져 있고, 법적 한도(EU 태아 1 mSv, 한국 하복부 2 mSv)는 그 사이에 놓인다. 한국 치과에서 실제 작동하는 장치는

- `bms-orofacial-pain-neuropathic-mechanism-overview` [overviews] (HIGH-far→mcmillan-2016-interventions-treating-burning-mouth, 'refut' · 반증)
  - **근거 문장**: - **Certainty check** ([[oral-medicine/burning-mouth-syndrome/mcmillan-2016-interventions-treating-burning-mouth]], Cochrane SR, 23 RCTs, 1,121 participants, 83% female): when the same trial base is graded with GRADE, **every intervention — topical clonazepam included — is very low certainty (⊕⊝⊝⊝)**, driven by high risk of bias in 18/23 trials and small samples. Short-term benefit signals: electr
  - ▸ 출발(`bms-orofacial-pain-neuropathic-mechanism-overview`) 세줄: 일차성 구강작열감증후군 (Burning Mouth Syndrome, BMS) · 삼차신경 신경병증 **10편** 기전·치료 종합: 중추(등쪽뿔)/말초 두 층의 억제 상실(탈억제) — NKCC1/KCC2 Cl⁻ 항상성 붕괴 — 과 말초 소섬유신경병증(수내상피신경섬유밀도 30–60% 감소; Kouri 2024 SR)에 더해, 두 기전이 수렴하는 해부학적 종착지(삼차신경절→Sp5C "연수 등쪽뿔" 중추감작; Kim 2024), 외상후 삼차신경병증(PTNP)의 말초 캐스케이드(Korczeniewska 2

- `maxillary-anesthesia-innervation-variants-overview` [overviews] (HIGH-no-target, 'Contradict' · 반박·충돌)
  - **근거 문장**: ## 6. Contradictions and caveats
  - ▸ 출발(`maxillary-anesthesia-innervation-variants-overview`) 세줄: 상악 신경지배 해부 5편을 임상시험 3편·메타분석 1편과 맞대어 본 9편 종합 — [[overviews/mandibular-anesthesia-failure-accessory-innervation-overview]]의 상악 짝. 교과서 도식은 평균형이지 다수형이 아니다: 독립된 중상치조신경 (MSA)은 상악의 약 37–57%에만 있고, 제1대구치는 후상치조신경 (PSA)이 100% 지배 (MSA는 존재 시 28%, ASA 0%), 대구개공은 63.9%가 제3대구치 맞은편 (6,927공 메타분석),

- `trismus-limited-mouth-opening-overview` [overviews] (HIGH-no-target, '반론' · 반론)
  - **근거 문장**: > - **중요한 정정 — 스테로이드는 진통제가 아니다**: 이전 판은 "통증·부종·개구 세 가지를 동시에 줄인다"고 썼다. 그러나 RCT 40편 GRADE SR+MA(Miroshnychenko 2023)에서 진통 효과는 0–100 VAS 6시간 8.79점·24시간 8.89점 감소로 **최소중요차이 (Minimal Important Difference, MID) 10점 미만 = 미미함**이었고, 이것이 ADA 2024 권고 1.5(진통 보조제로서 코르티코스테로이드 반대)의 근거다. 다만 대형 NMA(Canellas 2022)는 dexamethasone 8 mg 점막하 투여에서 1일차 통증 감소를 보고해 진통 축은 측정 시점에 따라 갈린다. **개구·부종 효과는 이 반론과 무관하게 유지**(Miroshnych
  - ▸ 출발(`trismus-limited-mouth-opening-overview`) 세줄: 논문 9편 종합(진단·분류 2편: 서술적 리뷰 1·증례보고 1 / 예방 6편: SR+MA 5·RCT 1 / 의원성 원인 보강 RCT 1) — 개구장애 (Trismus)를 **진단명이 아니라 감별이 필요한 징후**로 다룬다. 정의는 절치간 거리 (Interincisal Distance) **35 mm 미만**(정상 40–60 mm). Falletti 2026은 **신경학적 vs 비신경학적 × 구조적 vs 비구조적**의 4분면 병인 분류를 제안하며, 그 가치는 **분면마다 치료 방향이 갈린다**는 데

- `implant-placement-timing-immediate-early-delayed` [overviews] (HIGH-far→findler-2026-clinical-success-rates-of-dental, '반론' · 반론)
  - **근거 문장**: > - **[2026-11-17 신규] 명제 1에 대한 실세계 반론(Findler 2026, 국가 코호트 158,824개)**: 선별된 RCT와 달리 전국 등록자료에서는 **즉시식립이 독립 실패 위험인자**(실패 3.08% vs 조기/지연 2.07%, 오즈비(Odds Ratio, OR) 1.487, p<0.000)였고 실패의 70%가 1년 내. 즉시식립 자체가 위험을 높인다는 Tonetti 2017·Esposito 2010의 방향과 같은데, "선택된 증례" 조건이 깨지는 실세계 규모에서 그 기술 민감성이 드러남. 단 행정 코딩 설계·무작위배정 아님 — 인과 아닌 위험 연관으로 해석. [[immediate-implant/findler-2026-clinical-success-rates-of-dental]]
  - ▸ 출발(`implant-placement-timing-immediate-early-delayed`) 세줄: 15편 종합(RCT 2, SR+MA 2, 서술고찰 다수; 2026 Yang RCT 포함) + 2026 국가 코호트 추가분(Findler 2026): ITI Type 1–4 시점 전반에서 선택된 증례의 임플란트 생존율은 대체로 동등하나, 심미·생물학적 비용은 즉시(Type 1) 식립에 집중 — Tonetti 2017 RCT(n=124)에서 즉시식립이 12주 지연 대비 골증대 필요(72% vs 44%)·창상실패(26% vs 5%)·부적절 심미(42% vs 19%) 더 많음. 조기(Type 2/3) 식

- `implant-placement-timing-immediate-early-delayed` [overviews] (HIGH-far→bineviciute-2024-attitudes-surgeons-immediate-implant-survey, 'at odds' · 상충)
  - **근거 문장**: | [[immediate-implant/bineviciute-2024-attitudes-surgeons-immediate-implant-survey]] | cross-sectional | 186 clinicians | Clinician *belief*, not outcome: 91.7–96.9% treat a >5 mm periapical lesion as a contraindication — at odds with Pranckeviciene 2024; low socket-classification uptake (33.9–43.1%). |
  - ▸ 출발(`implant-placement-timing-immediate-early-delayed`) 세줄: 15편 종합(RCT 2, SR+MA 2, 서술고찰 다수; 2026 Yang RCT 포함) + 2026 국가 코호트 추가분(Findler 2026): ITI Type 1–4 시점 전반에서 선택된 증례의 임플란트 생존율은 대체로 동등하나, 심미·생물학적 비용은 즉시(Type 1) 식립에 집중 — Tonetti 2017 RCT(n=124)에서 즉시식립이 12주 지연 대비 골증대 필요(72% vs 44%)·창상실패(26% vs 5%)·부적절 심미(42% vs 19%) 더 많음. 조기(Type 2/3) 식

- `socket-preservation-classification-healing-biology-overview` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: - **Limits.** Retrospective, one surgeon, Class IV had 3 implants in each jaw, graft materials differed by class, and the paper contradicts itself on which maxillary pairwise comparisons were significant (Results/table say II and III vs IV; Abstract/Discussion say vs I). It does not test the ST system directly.
  - ▸ 출발(`socket-preservation-classification-healing-biology-overview`) 세줄: 이 하위 종합은 모체 ARP 종합의 소켓 분류와 치유 생물학 축을 담는다: ST 분류, CBCT 오목 예측 지표, 번들골 소실, 콜라겐 플러그 기전, 전임상 세포 수준 연구. ARP는 협측골이 얇지만 온전하거나 열창이 있는 소켓(ST1B, ST2)에서 이득이 가장 크고, 이식재 흡수는 환자 특성이 아니라 결손 기하가 예측한다. 여기서 분류를 임플란트 결과까지 추적한 한 편(Chang 2021)에서 생존율은 분류별 차이가 없었고, 치료기간 차이는 식립 부위와 치주염으로 설명됐다. 콜라겐 플러그는 공

- `clear-aligner-efficacy-accelerated-overview` [overviews] (SOFT→charoenrat-2025-clear-aligner-anterior-open-bite-molar-intrusion-sr-ma, 'whereas' · 반면(대조))
  - **근거 문장**: Vertical correction — specifically anterior open bite — shows a distinctive aligner mechanism: an SR+MA ([[orthodontics/clear-aligner/charoenrat-2025-clear-aligner-anterior-open-bite-molar-intrusion-sr-ma]], 10 studies, no RCTs) found CAT closes open bite predominantly via **incisor extrusion** (U1 +0.87 mm, L1 +1.06 mm) with **no significant molar intrusion**, whereas fixed appliances with tempor
  - ▸ 출발(`clear-aligner-efficacy-accelerated-overview`) 세줄: 이 하위 종합은 모체 투명교정 종합의 효능 대 고정장치 절과 가속 보조 절을 담는다. 단순 비발치 부정교합에서는 치열 결과가 고정장치와 같지만, 중증 증례와 torque·회전·압입형 이동에서는 열세이고, 발치 증례에서는 penalty가 누적된다. 발치 증례는 이동별 과교정을 계획에 넣고, 보고된 정확도 수치는 보장치가 아니라 상담 기준치로 쓴다.
  - ▸ 대상(`charoenrat-2025-clear-aligner-anterior-open-bite-molar-intrusion-sr-ma`) 세줄: SR+MA (PRISMA/PROSPERO, 10편 — non-RCT 4편·전후비교 6편): 전치부 개방교합 교정에서 투명교정(Clear Aligner Treatment, CAT)과 TAD 병용 고정식 장치(FATADs)를 비교. CAT는 절치 정출(상악 +0.87 mm, 하악 +1.06 mm)로 overbite를 +2.77 mm 증가시키나 구치 압하는 유의하지 않았고, FATADs는 구치 압하(상악 +1.88 mm, 하악 +0.45 mm)를 통해 CAT보다 +1.64 mm 더 큰 overbite 

- `clear-aligner-efficacy-accelerated-overview` [overviews] (AMBIG→meade-2026-invisalign-lite-efficacy-retrospective, 'whereas' · 반면(대조))
  - **근거 문장**: Vertical correction — specifically anterior open bite — shows a distinctive aligner mechanism: an SR+MA ([[orthodontics/clear-aligner/charoenrat-2025-clear-aligner-anterior-open-bite-molar-intrusion-sr-ma]], 10 studies, no RCTs) found CAT closes open bite predominantly via **incisor extrusion** (U1 +0.87 mm, L1 +1.06 mm) with **no significant molar intrusion**, whereas fixed appliances with tempor
  - ▸ 출발(`clear-aligner-efficacy-accelerated-overview`) 세줄: 이 하위 종합은 모체 투명교정 종합의 효능 대 고정장치 절과 가속 보조 절을 담는다. 단순 비발치 부정교합에서는 치열 결과가 고정장치와 같지만, 중증 증례와 torque·회전·압입형 이동에서는 열세이고, 발치 증례에서는 penalty가 누적된다. 발치 증례는 이동별 과교정을 계획에 넣고, 보고된 정확도 수치는 보장치가 아니라 상담 기준치로 쓴다.

- `dbbm-allograft-particle-size-long-term-safety-overview` [overviews] (HIGH-no-target, 'counterpoint' · 반대 논점)
  - **근거 문장**: **Same graft category, different healing dynamics (Sousa 2026, animal, 54 Wistar rats)**: this is the axis's cautionary counterpoint. Two commercially distinct collagen-containing bovine xenografts — Bio-Oss Collagen® (~90% HA/~10% collagen) and Extra Graft XG13® (~75% HA/~25% collagen) — were compared head-to-head in 5-mm rat calvarial critical-size defects at 7/14/28 days. Early inflammatory and
  - ▸ 출발(`dbbm-allograft-particle-size-long-term-safety-overview`) 세줄: 이 하위 종합은 모체 DBBM 종합의 마지막 네 축을 담는다: 동종골 대안과 잔존 이식재 지표, DBBM 입자 크기, 이종골-동종골 동등성과 장기 안전성, 세포 기전과 제품별 치유 변동. 동종골과 DBBM은 생활골이 비슷하고 동종골의 교체가 더 빠르며, 입자 크기와 이종골 공급원은 조직계측 결과를 바꾸지 않아 효능에서는 서로 대체 가능한 쪽으로 지지된다. 임플란트 생존이 이식재의 장기 안전성을 보증하지는 않는다. 합병증이 2–13년 뒤 GRADE 낮은 근거로 보고되며, 범주 라벨보다 제품 수준 차

- `healing-abutment-reuse-single-use-controversy-overview` [overviews] (HIGH-no-target, '뒤집' · 뒤집음)
  - **근거 문장**: > - **청결도 축 — 효과적 보조법**: 세 논문이 "특정 프로토콜이면 거의 미사용 표면"을 보인다 — ①**1% 차아염소산나트륨 (Sodium Hypochlorite, NaOCl)+초음파**로 성숙 바이오필름 **99.7%** 제거, SEM/EDX상 신품과 동등(Çetinsoy 2026); ②**3% NaOCl 또는 글리신 분말 에어폴리싱 (Glycine Air Polishing)** 추가 시 body 표면 오염 최저(에어폴리싱 1.7±1.1%·3% NaOCl 2.4±1.1% vs 대조 6.1%·12% 클로르헥시딘 (Chlorhexidine, CHX) 5.4%·3% 과산화수소 (Hydrogen Peroxide, H2O2) 4.6%, p<0.001; Naghsh 2024) — 뒤집어 말하면 **CHX·H
  - ▸ 출발(`healing-abutment-reuse-single-use-controversy-overview`) 세줄: 힐링 어버트먼트 재사용 논쟁을 청결도 축(미사용 표면 복원 가능?)과 생물학적 반응 축(깨끗해도 염증 안 내나?)으로 분리한 재사용 논문 8편 + 인접 임상결과 1편 종합: 2편 SR은 어떤 통상 프로토콜도 100% 미사용 표면을 복원 못 하고, 멸균 후 잔류 단백질이 나사산·드라이버홀 요철부에 집중됨을 일치시킨다. 1% NaOCl + 초음파(바이오필름 99.7% 제거, Çetinsoy 2026), 글리신 에어폴리싱·3% NaOCl(CHX·H2O2는 대조군 대비 이득 없음; Naghsh 2024)

- `healing-abutment-reuse-single-use-controversy-overview` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: > - **축 간 충돌(contradiction)**: Kyaw(청결도 축, in vitro) "엄격 프로토콜이면 다회 재사용 OK" ↔ Abreu(생물학 축, in vitro) "깨끗해도 염증 유발 → 재사용 불가". 둘 다 옳을 수 있다 — 서로 **다른 종말점(endpoint)** 을 측정하기 때문. 이 충돌이 논쟁의 미해결 핵심.
  - ▸ 출발(`healing-abutment-reuse-single-use-controversy-overview`) 세줄: 힐링 어버트먼트 재사용 논쟁을 청결도 축(미사용 표면 복원 가능?)과 생물학적 반응 축(깨끗해도 염증 안 내나?)으로 분리한 재사용 논문 8편 + 인접 임상결과 1편 종합: 2편 SR은 어떤 통상 프로토콜도 100% 미사용 표면을 복원 못 하고, 멸균 후 잔류 단백질이 나사산·드라이버홀 요철부에 집중됨을 일치시킨다. 1% NaOCl + 초음파(바이오필름 99.7% 제거, Çetinsoy 2026), 글리신 에어폴리싱·3% NaOCl(CHX·H2O2는 대조군 대비 이득 없음; Naghsh 2024)

- `healing-abutment-reuse-single-use-controversy-overview` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: Manufacturers label HAs single-use yet 98.1% of implantologists reuse them (cost the primary driver, 71.2%) without informing patients (94.5%); crucially, zero clinical-outcome studies link reuse to peri-implant infection, bone loss, or failure — the nearest clinical-endpoint evidence the wiki holds (Canullo 2020 SR+MA on titanium HA *surface* differences) is null short-term and contradictory long
  - ▸ 출발(`healing-abutment-reuse-single-use-controversy-overview`) 세줄: 힐링 어버트먼트 재사용 논쟁을 청결도 축(미사용 표면 복원 가능?)과 생물학적 반응 축(깨끗해도 염증 안 내나?)으로 분리한 재사용 논문 8편 + 인접 임상결과 1편 종합: 2편 SR은 어떤 통상 프로토콜도 100% 미사용 표면을 복원 못 하고, 멸균 후 잔류 단백질이 나사산·드라이버홀 요철부에 집중됨을 일치시킨다. 1% NaOCl + 초음파(바이오필름 99.7% 제거, Çetinsoy 2026), 글리신 에어폴리싱·3% NaOCl(CHX·H2O2는 대조군 대비 이득 없음; Naghsh 2024)

- `healing-abutment-reuse-single-use-controversy-overview` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: - **The core unresolved contradiction:** Kyaw (cleanliness axis, in vitro) concludes reuse is acceptable with a rigorous protocol; Abreu (biologic axis, in vitro) concludes reuse is not acceptable because cleanliness ≠ inertness. Both can be internally valid because they measure different endpoints. Neither is a clinical outcome.
  - ▸ 출발(`healing-abutment-reuse-single-use-controversy-overview`) 세줄: 힐링 어버트먼트 재사용 논쟁을 청결도 축(미사용 표면 복원 가능?)과 생물학적 반응 축(깨끗해도 염증 안 내나?)으로 분리한 재사용 논문 8편 + 인접 임상결과 1편 종합: 2편 SR은 어떤 통상 프로토콜도 100% 미사용 표면을 복원 못 하고, 멸균 후 잔류 단백질이 나사산·드라이버홀 요철부에 집중됨을 일치시킨다. 1% NaOCl + 초음파(바이오필름 99.7% 제거, Çetinsoy 2026), 글리신 에어폴리싱·3% NaOCl(CHX·H2O2는 대조군 대비 이득 없음; Naghsh 2024)

- `healing-abutment-reuse-single-use-controversy-overview` [overviews] (HIGH-far→canullo-2020-titanium-abutment-surface-peri-implant-tissue-ma, 'contradict' · 반박·충돌)
  - **근거 문장**: - **The mechanistic chain has an untested middle link (adjacent evidence).** The single-use rationale runs: repeated reprocessing oxidizes/roughens the titanium surface → the altered surface retains biofilm and degrades the mucosal seal → peri-implant disease. Only the *first* link is documented here (Kyaw's micro-gap worsening under repeated NaOCl-only cleaning; Paganotto's cited oxidation mechan
  - ▸ 출발(`healing-abutment-reuse-single-use-controversy-overview`) 세줄: 힐링 어버트먼트 재사용 논쟁을 청결도 축(미사용 표면 복원 가능?)과 생물학적 반응 축(깨끗해도 염증 안 내나?)으로 분리한 재사용 논문 8편 + 인접 임상결과 1편 종합: 2편 SR은 어떤 통상 프로토콜도 100% 미사용 표면을 복원 못 하고, 멸균 후 잔류 단백질이 나사산·드라이버홀 요철부에 집중됨을 일치시킨다. 1% NaOCl + 초음파(바이오필름 99.7% 제거, Çetinsoy 2026), 글리신 에어폴리싱·3% NaOCl(CHX·H2O2는 대조군 대비 이득 없음; Naghsh 2024)

- `healing-abutment-reuse-single-use-controversy-overview` [overviews] (SOFT→jahanbin-2025-reused-miniscrew-stability-sr-ma, 'whereas' · 반면(대조))
  - **근거 문장**: - **Cross-device analogues locate where the decoupling bites (added 2026-12-21).** With zero clinical-outcome studies on reused HAs, the nearest tests of the same question come from other reprocessed small devices, and they sort by endpoint. Where the endpoint is *device function*, reuse holds: SmartPegs gave stable ISQ readings across 400 repeated measurements, 400 attach–detach cycles, and six c
  - ▸ 출발(`healing-abutment-reuse-single-use-controversy-overview`) 세줄: 힐링 어버트먼트 재사용 논쟁을 청결도 축(미사용 표면 복원 가능?)과 생물학적 반응 축(깨끗해도 염증 안 내나?)으로 분리한 재사용 논문 8편 + 인접 임상결과 1편 종합: 2편 SR은 어떤 통상 프로토콜도 100% 미사용 표면을 복원 못 하고, 멸균 후 잔류 단백질이 나사산·드라이버홀 요철부에 집중됨을 일치시킨다. 1% NaOCl + 초음파(바이오필름 99.7% 제거, Çetinsoy 2026), 글리신 에어폴리싱·3% NaOCl(CHX·H2O2는 대조군 대비 이득 없음; Naghsh 2024)
  - ▸ 대상(`jahanbin-2025-reused-miniscrew-stability-sr-ma`) 세줄: 재사용 교정용 미니스크류 대 신품을 기계적·임상적으로 비교한 SR+MA (18편: 회수-멸균 13편, 미사용-멸균 5편). 체외 삽입·제거·파절 토크는 새 것과 유의한 차이 없으나, 임상 연구 메타분석에서는 재사용 스크류의 실패율이 유의하게 더 높았다(보고 RR 0.46, 95% CI 0.24–0.69 — 초록에 비교 기준군이 없어 RR 수치 자체는 해석 불가, 저자 결론만 사용). 멸균만으로는 역학적 특성이 보존되지만 실제 임상 재사용 시 실패 위험이 높아짐 — 멸균 방법·삽입 술기·환자 해부학

- `healing-abutment-reuse-single-use-controversy-overview` [overviews] (AMBIG→dioguardi-2020-management-instrument-sterilization-workflow-endodontics, 'whereas' · 반면(대조))
  - **근거 문장**: - **Cross-device analogues locate where the decoupling bites (added 2026-12-21).** With zero clinical-outcome studies on reused HAs, the nearest tests of the same question come from other reprocessed small devices, and they sort by endpoint. Where the endpoint is *device function*, reuse holds: SmartPegs gave stable ISQ readings across 400 repeated measurements, 400 attach–detach cycles, and six c
  - ▸ 출발(`healing-abutment-reuse-single-use-controversy-overview`) 세줄: 힐링 어버트먼트 재사용 논쟁을 청결도 축(미사용 표면 복원 가능?)과 생물학적 반응 축(깨끗해도 염증 안 내나?)으로 분리한 재사용 논문 8편 + 인접 임상결과 1편 종합: 2편 SR은 어떤 통상 프로토콜도 100% 미사용 표면을 복원 못 하고, 멸균 후 잔류 단백질이 나사산·드라이버홀 요철부에 집중됨을 일치시킨다. 1% NaOCl + 초음파(바이오필름 99.7% 제거, Çetinsoy 2026), 글리신 에어폴리싱·3% NaOCl(CHX·H2O2는 대조군 대비 이득 없음; Naghsh 2024)

- `healing-abutment-reuse-single-use-controversy-overview` [overviews] (AMBIG→fernandezpazos-2018-fracture-deformation-protaper-next, 'whereas' · 반면(대조))
  - **근거 문장**: - **Cross-device analogues locate where the decoupling bites (added 2026-12-21).** With zero clinical-outcome studies on reused HAs, the nearest tests of the same question come from other reprocessed small devices, and they sort by endpoint. Where the endpoint is *device function*, reuse holds: SmartPegs gave stable ISQ readings across 400 repeated measurements, 400 attach–detach cycles, and six c
  - ▸ 출발(`healing-abutment-reuse-single-use-controversy-overview`) 세줄: 힐링 어버트먼트 재사용 논쟁을 청결도 축(미사용 표면 복원 가능?)과 생물학적 반응 축(깨끗해도 염증 안 내나?)으로 분리한 재사용 논문 8편 + 인접 임상결과 1편 종합: 2편 SR은 어떤 통상 프로토콜도 100% 미사용 표면을 복원 못 하고, 멸균 후 잔류 단백질이 나사산·드라이버홀 요철부에 집중됨을 일치시킨다. 1% NaOCl + 초음파(바이오필름 99.7% 제거, Çetinsoy 2026), 글리신 에어폴리싱·3% NaOCl(CHX·H2O2는 대조군 대비 이득 없음; Naghsh 2024)

- `healing-abutment-reuse-single-use-controversy-overview` [overviews] (AMBIG→won-2008-smartpeg-sterilization-rfa-implant-stability, 'whereas' · 반면(대조))
  - **근거 문장**: - **Cross-device analogues locate where the decoupling bites (added 2026-12-21).** With zero clinical-outcome studies on reused HAs, the nearest tests of the same question come from other reprocessed small devices, and they sort by endpoint. Where the endpoint is *device function*, reuse holds: SmartPegs gave stable ISQ readings across 400 repeated measurements, 400 attach–detach cycles, and six c
  - ▸ 출발(`healing-abutment-reuse-single-use-controversy-overview`) 세줄: 힐링 어버트먼트 재사용 논쟁을 청결도 축(미사용 표면 복원 가능?)과 생물학적 반응 축(깨끗해도 염증 안 내나?)으로 분리한 재사용 논문 8편 + 인접 임상결과 1편 종합: 2편 SR은 어떤 통상 프로토콜도 100% 미사용 표면을 복원 못 하고, 멸균 후 잔류 단백질이 나사산·드라이버홀 요철부에 집중됨을 일치시킨다. 1% NaOCl + 초음파(바이오필름 99.7% 제거, Çetinsoy 2026), 글리신 에어폴리싱·3% NaOCl(CHX·H2O2는 대조군 대비 이득 없음; Naghsh 2024)

- `healing-abutment-reuse-single-use-controversy-overview` [overviews] (HIGH-far→canullo-2020-titanium-abutment-surface-peri-implant-tissue-ma, 'contradict' · 반박·충돌)
  - **근거 문장**: | [[implants/soft-tissue/canullo-2020-titanium-abutment-surface-peri-implant-tissue-ma]] | SR+MA (4 RCT, 2 CCT) | 118 patients / 182 implants | **Adjacent — clinical-endpoint bound** | Titanium HA *surface* differences → no short-term difference in plaque (P=0.091), BoP (P=0.099), PD (P=0.488); 5–6 y studies contradictory. Tests deliberate surface modification, NOT reprocessing damage — bounds the
  - ▸ 출발(`healing-abutment-reuse-single-use-controversy-overview`) 세줄: 힐링 어버트먼트 재사용 논쟁을 청결도 축(미사용 표면 복원 가능?)과 생물학적 반응 축(깨끗해도 염증 안 내나?)으로 분리한 재사용 논문 8편 + 인접 임상결과 1편 종합: 2편 SR은 어떤 통상 프로토콜도 100% 미사용 표면을 복원 못 하고, 멸균 후 잔류 단백질이 나사산·드라이버홀 요철부에 집중됨을 일치시킨다. 1% NaOCl + 초음파(바이오필름 99.7% 제거, Çetinsoy 2026), 글리신 에어폴리싱·3% NaOCl(CHX·H2O2는 대조군 대비 이득 없음; Naghsh 2024)

- `systemic-disease-ckd-ssc-diabetes-osteoporosis-dental-overview` [overviews] (HIGH-far→fernandes-2015-immunologic-glycemic-postextraction-t2dm, 'contradict' · 반박·충돌)
  - **근거 문장**: - [[oral-surgery/fernandes-2015-immunologic-glycemic-postextraction-t2dm]] — prospective case-control (T2DM n=53 vs controls n=29): even with impaired neutrophil function and poor glycemic control, NO increase in postextraction complications — contradicts intuitive expectation; JADA 2015 Vol 146 Issue 8
  - ▸ 출발(`systemic-disease-ckd-ssc-diabetes-osteoporosis-dental-overview`) 세줄: 소아 CKD·당뇨+골다공증(임플란트)·전신경화증 3종의 구강·치과적 영향을 세 편의 서술적 종설(Elhusseiny 2024, Guadarrama Bello 2026, Sharma 2024)로 종합한 합성 개요. 소아 CKD는 타액 완충으로 우식은 적으나 법랑질 형성저하(31–83%)·치은출혈(95.8%)이 두드러지고; 당뇨는 대사 이상(AGE-RAGE·M1 염증)으로 임플란트 통합을 저해하고 골다공증은 골 구조를 악화(BIC·BV/TV 감소)시키나 조절 양호 시 생존율 >90%; 전신경화증은 소

- `bone-regeneration-protocol-ladder` [overviews] (SOFT→brunello-2026-global-consensus-maintenance, 'disagree' · 불일치)
  - **근거 문장**: - [[bone-regeneration/brunello-2026-global-consensus-maintenance]] [consensus] — survey of 116 experts on the augmented edentulous maxilla: 44 of 94 statements reached consensus, including annual pocket charting and intraoral radiographs; experts disagreed on routine CBCT follow-up.
  - ▸ 출발(`bone-regeneration-protocol-ladder`) 세줄: 치조제 보존술 (Alveolar Ridge Preservation, ARP) 4축 결정 ladder 종합 — 자연 치유 흡수(수평 −3.79mm, 수직 −1.24~1.67mm, 6개월; 수평 우세), ARP 효과(수평 1.86–2.19mm 감소), 이식재 비교, 차폐막·연조직봉쇄 조합. 이식재 간 임상 차이는 미미(Bio-Oss ≈ 자가골; 단 코팅 β-TCP는 자연치유보다 나빴음, Jung 2013); 2026-12 성분 네트워크 메타분석(Zhang 2026, 확실성 낮음)은 차폐막을 최대 기여
  - ▸ 대상(`brunello-2026-global-consensus-maintenance`) 세줄: 2025년 제1차 글로벌 임상 가이드라인 합의(GCCG) 사전 설문조사: 43개국 217명 전문가 대상, 116명 완료(응답률 53.5%). 무치악 상악 재건(상악동거상/골증대 포함) 94개 진술 중 44개(46.8%) 합의, 4개(4.3%) 강력 합의 도출. 유지관리 섹션: 연 1회 전악 포켓 차트(85.4%)와 치근단 방사선(78.5%) 합의, 루틴 CBCT는 반대(77.7%), 파노라마 방사선은 합의 불성립. 향후 연구 필수 아웃컴으로 수술/보철/생물학적 합병증과 변연골소실 강력 합의.

- `black-stain-caries-protection-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: > - **타액 signature**: 철·나트륨·구리·칼슘·인산 농도↑, pH↑, 유량↓ (Al-Shareef); 칼슘·완충능↑ (Żyła). 단 **타액 철은 상충**: Ortiz-López 2018에서는 착색군이 오히려 낮음(5.4 대 63.9 µg/dl; 단변량 p = 0.066, 다변량 p = 0.018), pH 상승은 일치(8.0 대 7.2). 과포화·고완충 환경이 탈회를 억제 → 보호의 한 축.
  - ▸ 출발(`black-stain-caries-protection-overview`) 세줄: 치아 흑색착색 (Black Stain, BS) 32편 종합: 우식과 대체로 역상관을 보이는 외인성 착색이며, 널리 인용되는 황화철(FeS) 침착설은 상충(Parnas 2013 금속 미검출 vs Zhang 2017 철 증가) — SR+MA (Mousa 2022, 14편) 에서 우식 교차비(OR) 0.67 (95% CI 0.54–0.82), 우식치 −0.98개; 후속 SR+MA도 OR 0.53 (Borrell-Garcia 2025). 미생물 정체는 이질적: 방선균 (Actinomyces)은 배양·PC

- `black-stain-caries-protection-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: > - **확신도**: 역상관은 방향이 대체로 일치하나 전부 단면·환자-대조군 근거라 중등도; 착색 기전은 **상충**; 미생물 정체(축 3)·인과 방향은 미결(이질성·NGS vs 배양 불일치).
  - ▸ 출발(`black-stain-caries-protection-overview`) 세줄: 치아 흑색착색 (Black Stain, BS) 32편 종합: 우식과 대체로 역상관을 보이는 외인성 착색이며, 널리 인용되는 황화철(FeS) 침착설은 상충(Parnas 2013 금속 미검출 vs Zhang 2017 철 증가) — SR+MA (Mousa 2022, 14편) 에서 우식 교차비(OR) 0.67 (95% CI 0.54–0.82), 우식치 −0.98개; 후속 SR+MA도 OR 0.53 (Borrell-Garcia 2025). 미생물 정체는 이질적: 방선균 (Actinomyces)은 배양·PC

- `black-stain-caries-protection-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: 치아 흑색착색 (Black Stain, BS) 32편 종합: 우식과 대체로 역상관을 보이는 외인성 착색이며, 널리 인용되는 황화철(FeS) 침착설은 상충(Parnas 2013 금속 미검출 vs Zhang 2017 철 증가) — SR+MA (Mousa 2022, 14편) 에서 우식 교차비(OR) 0.67 (95% CI 0.54–0.82), 우식치 −0.98개; 후속 SR+MA도 OR 0.53 (Borrell-Garcia 2025).
  - ▸ 출발(`black-stain-caries-protection-overview`) 세줄: 치아 흑색착색 (Black Stain, BS) 32편 종합: 우식과 대체로 역상관을 보이는 외인성 착색이며, 널리 인용되는 황화철(FeS) 침착설은 상충(Parnas 2013 금속 미검출 vs Zhang 2017 철 증가) — SR+MA (Mousa 2022, 14편) 에서 우식 교차비(OR) 0.67 (95% CI 0.54–0.82), 우식치 −0.98개; 후속 SR+MA도 OR 0.53 (Borrell-Garcia 2025). 미생물 정체는 이질적: 방선균 (Actinomyces)은 배양·PC

- `cervical-composite-isolation-strategy-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: > - **코드를 무리하게 깊이 넣지 말 것 (역방향 위험)**: Schätzle (2001, 26년 prospective)은 치은연하 충전 마진이 plaque·치은지수(Gingival Index, GI, 7회 조사 전부 p=0.001)·부착소실을 증가시킴을 보고. 격리를 위해 마진을 억지로 치은연하로 만드는 것은 장기 치주 손해가 될 수 있다 — "격리 위해 깊게"와 "치주 위해 얕게"의 상충.
  - ▸ 출발(`cervical-composite-isolation-strategy-overview`) 세줄: 20편 종합: 치경부 레진 성공의 결정 변수는 치은압배코드(retraction cord)가 아닌 오염·수분 차단(dry field) — Cochrane SR+MA(Miao 2021)에서 러버댐 수분통제가 6개월 NCCL 레진 생존율 향상(OR 2.29, 낮은 근거수준); 코드는 치은연하 마진에서 열구액(GCF)을 막는 여러 수단 중 하나이며 접착 원칙이 목적. 마진 위치가 코드 필요성을 결정: 치은연상 마진 → 코드 불필요; 치은연하 마진에서 GCF가 새는 경우에만 기계적 압배가 의미 있음; 치은

- `cervical-composite-isolation-strategy-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: 마진 위치가 코드 필요성을 결정: 치은연상 마진 → 코드 불필요; 치은연하 마진에서 GCF가 새는 경우에만 기계적 압배가 의미 있음; 치은연하 충전 마진은 플라크·치은지수(GI)·부착소실을 증가시킴(Schätzle 2001, 26년 전향, 7회 조사 전부 p=0.001) — "격리 위해 깊게"와 "치주 위해 얕게"의 상충.
  - ▸ 출발(`cervical-composite-isolation-strategy-overview`) 세줄: 20편 종합: 치경부 레진 성공의 결정 변수는 치은압배코드(retraction cord)가 아닌 오염·수분 차단(dry field) — Cochrane SR+MA(Miao 2021)에서 러버댐 수분통제가 6개월 NCCL 레진 생존율 향상(OR 2.29, 낮은 근거수준); 코드는 치은연하 마진에서 열구액(GCF)을 막는 여러 수단 중 하나이며 접착 원칙이 목적. 마진 위치가 코드 필요성을 결정: 치은연상 마진 → 코드 불필요; 치은연하 마진에서 GCF가 새는 경우에만 기계적 압배가 의미 있음; 치은

- `cervical-composite-isolation-strategy-overview` [overviews] (SOFT→fernandez-2026-direct-restorations-longevity-umbrella-review, 'whereas' · 반면(대조))
  - **근거 문장**: **Axis 7 — Material alternatives when retention keeps failing.** In sclerotic NCCLs restored without mechanical preparation, [[resin-bonding/gostemeyer-2021-glass-hybrid-nanocomposite-sclerotic-nccl-18m-rct]] (18-month interim) and its 3-year report [[resin-bonding/schwendicke-2021-glass-hybrid-composite-nccl-3year-rct]] (both abstract-only) found no survival difference between a glass hybrid and 
  - ▸ 출발(`cervical-composite-isolation-strategy-overview`) 세줄: 20편 종합: 치경부 레진 성공의 결정 변수는 치은압배코드(retraction cord)가 아닌 오염·수분 차단(dry field) — Cochrane SR+MA(Miao 2021)에서 러버댐 수분통제가 6개월 NCCL 레진 생존율 향상(OR 2.29, 낮은 근거수준); 코드는 치은연하 마진에서 열구액(GCF)을 막는 여러 수단 중 하나이며 접착 원칙이 목적. 마진 위치가 코드 필요성을 결정: 치은연상 마진 → 코드 불필요; 치은연하 마진에서 GCF가 새는 경우에만 기계적 압배가 의미 있음; 치은
  - ▸ 대상(`fernandez-2026-direct-restorations-longevity-umbrella-review`) 세줄: 우산 리뷰 (Umbrella review): 체계적 문헌고찰·메타분석 16편 (2012–2025, 수복물 >15,000개, 추적 6–120개월)을 AMSTAR 2와 GRADE로 평가해 구치부 및 비우식성 치경부 병소 (Non-Carious Cervical Lesion, NCCL)의 직접수복 재료 (복합레진·벌크필·오모서·글래스아이오노머)의 임상 수명을 종합했다. 기존 복합레진은 5년 생존율 90% 초과 (특히 다단계 접착제), 벌크필은 단·중기 실패율 7% 미만, 오모서 (Ormocer) 복합레진

- `cervical-composite-isolation-strategy-overview` [overviews] (AMBIG→schwendicke-2021-glass-hybrid-composite-nccl-3year-rct, 'whereas' · 반면(대조))
  - **근거 문장**: **Axis 7 — Material alternatives when retention keeps failing.** In sclerotic NCCLs restored without mechanical preparation, [[resin-bonding/gostemeyer-2021-glass-hybrid-nanocomposite-sclerotic-nccl-18m-rct]] (18-month interim) and its 3-year report [[resin-bonding/schwendicke-2021-glass-hybrid-composite-nccl-3year-rct]] (both abstract-only) found no survival difference between a glass hybrid and 
  - ▸ 출발(`cervical-composite-isolation-strategy-overview`) 세줄: 20편 종합: 치경부 레진 성공의 결정 변수는 치은압배코드(retraction cord)가 아닌 오염·수분 차단(dry field) — Cochrane SR+MA(Miao 2021)에서 러버댐 수분통제가 6개월 NCCL 레진 생존율 향상(OR 2.29, 낮은 근거수준); 코드는 치은연하 마진에서 열구액(GCF)을 막는 여러 수단 중 하나이며 접착 원칙이 목적. 마진 위치가 코드 필요성을 결정: 치은연상 마진 → 코드 불필요; 치은연하 마진에서 GCF가 새는 경우에만 기계적 압배가 의미 있음; 치은

- `cervical-composite-isolation-strategy-overview` [overviews] (AMBIG→gostemeyer-2021-glass-hybrid-nanocomposite-sclerotic-nccl-18m-rct, 'whereas' · 반면(대조))
  - **근거 문장**: **Axis 7 — Material alternatives when retention keeps failing.** In sclerotic NCCLs restored without mechanical preparation, [[resin-bonding/gostemeyer-2021-glass-hybrid-nanocomposite-sclerotic-nccl-18m-rct]] (18-month interim) and its 3-year report [[resin-bonding/schwendicke-2021-glass-hybrid-composite-nccl-3year-rct]] (both abstract-only) found no survival difference between a glass hybrid and 
  - ▸ 출발(`cervical-composite-isolation-strategy-overview`) 세줄: 20편 종합: 치경부 레진 성공의 결정 변수는 치은압배코드(retraction cord)가 아닌 오염·수분 차단(dry field) — Cochrane SR+MA(Miao 2021)에서 러버댐 수분통제가 6개월 NCCL 레진 생존율 향상(OR 2.29, 낮은 근거수준); 코드는 치은연하 마진에서 열구액(GCF)을 막는 여러 수단 중 하나이며 접착 원칙이 목적. 마진 위치가 코드 필요성을 결정: 치은연상 마진 → 코드 불필요; 치은연하 마진에서 GCF가 새는 경우에만 기계적 압배가 의미 있음; 치은

- `diabetic-patient-immediate-implant-decision` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: **The contradiction that shapes the answer.** Andrade 2021 (SR+MA, 5 quantitative studies) found **no survival penalty** for immediately *loaded* implants in type 2 DM — even in uncontrolled (high-HbA1c) patients (RR 1.08, 95% CI 0.87–1.33). Taken alone, this reads as "HbA1c is not a gate." But Al-Ansari 2022 — a large meta-analysis (89 studies, 68,290 implants) — reports a real diabetic failure s
  - ▸ 출발(`diabetic-patient-immediate-implant-decision`) 세줄: 당뇨 환자 즉시식립 가부를 여러 논문으로 종합한 페이지: DM은 절대 금기가 아니며, 결정은 **HbA1c 밴드(<8%/8–9%/≥9%)** 와 **부위(상악은 당뇨 실패 유의, 하악은 비유의)** 로 갈린다 — 두 SR+MA는 단기·하악 생존에선 일치하나 상악·장기 위험에선 충돌한다. 즉시식립(IIP)에 특화한 리(Li) 2026 SR+MA는 혈당조절 수준과 무관하게 생존율이 동등함을 재확인했으나, 변연골소실·탐침출혈은 혈당조절이 나쁠수록 유의하게 악화됨을 보였다. 에베네저 Ebenezer 20

- `diabetic-patient-immediate-implant-decision` [overviews] (SOFT→meza-mauricio-2019-diabetes-implant-failure-peri-implant, 'whereas' · 반면(대조))
  - **근거 문장**: - [[implants/survival/meza-mauricio-2019-diabetes-implant-failure-peri-implant]] [sr] — umbrella review of 12 systematic reviews: none of the three meta-analyses found a significant difference in implant failure between diabetic and non-diabetic patients, whereas peri-implantitis risk appeared higher. Half of the reviews were critically low quality.
  - ▸ 출발(`diabetic-patient-immediate-implant-decision`) 세줄: 당뇨 환자 즉시식립 가부를 여러 논문으로 종합한 페이지: DM은 절대 금기가 아니며, 결정은 **HbA1c 밴드(<8%/8–9%/≥9%)** 와 **부위(상악은 당뇨 실패 유의, 하악은 비유의)** 로 갈린다 — 두 SR+MA는 단기·하악 생존에선 일치하나 상악·장기 위험에선 충돌한다. 즉시식립(IIP)에 특화한 리(Li) 2026 SR+MA는 혈당조절 수준과 무관하게 생존율이 동등함을 재확인했으나, 변연골소실·탐침출혈은 혈당조절이 나쁠수록 유의하게 악화됨을 보였다. 에베네저 Ebenezer 20
  - ▸ 대상(`meza-mauricio-2019-diabetes-implant-failure-peri-implant`) 세줄: 당뇨병(DM)과 임플란트 합병증에 관한 체계적 문헌고찰 12편을 종합한 엄브렐라 리뷰(umbrella review) — MEDLINE/EMBASE/JBI/Cochrane/PROSPERO, 1990~2018년 5월, AMSTAR 2로 방법론적 질 평가. DM 환자의 임플란트 생존율 83.5~100%, 실패율 0~14.3%; "임플란트 실패"를 평가한 메타분석 3편 모두 DM 대 비DM 간 유의한 차이 없음; 반면 임플란트주위염(peri-implantitis, 임플란트 주위 골소실) 위험은 DM에서 

- `pulp-stones-clinical-overview` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: Three SR/MAs report positive associations with cardiovascular disease (OR 3.35), calcified atherosclerotic plaques (OR 1.70) and kidney stones (1.97), but the evidence is observational, confounded and of very low certainty, the kidney-stone finding is contradicted by another SR/MA, and no held paper tested pulp stones as a screening test.
  - ▸ 출발(`pulp-stones-clinical-overview`) 세줄: 치수결석 (Pulp Stones, PS)은 흔하고(개인 46%·치아 20%, 확실성 매우 낮음) 대구치, 특히 상악 제1대구치에 몰리며 연령과 우식·수복 치아에서 증가하고, 맹출 전 치아에서도 생기므로 국소 자극이 형성의 필수 조건은 아니다. 체계적 문헌고찰 3편이 심혈관질환(OR 3.35)·석회화 죽상경화반 (Calcified Atherosclerotic Plaque, CAP)(OR 1.70)·신장결석(1.97)과의 양의 연관을 보고했지만, 모두 교란이 있는 관찰연구 기반의 매우 낮은 확실성이고

- `pulp-stones-clinical-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: 체계적 문헌고찰 3편이 심혈관질환(OR 3.35)·석회화 죽상경화반 (Calcified Atherosclerotic Plaque, CAP)(OR 1.70)·신장결석(1.97)과의 양의 연관을 보고했지만, 모두 교란이 있는 관찰연구 기반의 매우 낮은 확실성이고 신장결석 연관은 다른 SR/MA와 상충하며, 선별검사 정확도를 검증한 보유 논문은 없다.
  - ▸ 출발(`pulp-stones-clinical-overview`) 세줄: 치수결석 (Pulp Stones, PS)은 흔하고(개인 46%·치아 20%, 확실성 매우 낮음) 대구치, 특히 상악 제1대구치에 몰리며 연령과 우식·수복 치아에서 증가하고, 맹출 전 치아에서도 생기므로 국소 자극이 형성의 필수 조건은 아니다. 체계적 문헌고찰 3편이 심혈관질환(OR 3.35)·석회화 죽상경화반 (Calcified Atherosclerotic Plaque, CAP)(OR 1.70)·신장결석(1.97)과의 양의 연관을 보고했지만, 모두 교란이 있는 관찰연구 기반의 매우 낮은 확실성이고

- `vertical-ridge-augmentation-overview` [overviews] (HIGH-no-target, '뒤집' · 뒤집음)
  - **근거 문장**: > - **합병증 자체는 드물다(≈11%)는 점이 예방 논리를 뒤집지 않는다**: 수직 골유도재생술(Guided Bone Regeneration, GBR) 전체 치유합병증은 부위 11.0%·환자 10.8%로 낮지만(Tay 2022), 발생 시 손실이 35%로 크기 때문에 **저빈도·고손실 구조 → 예방이 지배 전략**이다. 단 Ti-mesh의 노출률(16–35%)은 다른 차폐 방식의 수직 증대 합병증(11–17%)보다 높아, **메시는 상대적으로 술기민감한 선택지**다(Ng 2025). [확인]
  - ▸ 출발(`vertical-ridge-augmentation-overview`) 세줄: 26편 종합, 5축: 술식별 장기 임플란트주위 골소실(Peri-implant Bone Loss, PBL) 순위 SBB 0.66 < GBR 1.06 < Onlay 1.31 < Inlay 1.72 < 골신장술 1.81 mm(Cucchi 2024 SR+MA, 41개월); CAD/CAM Ti-mesh가 Ti강화 d-PTFE에 합병증에서 비열등, PROMs·통증·비용은 유의차 없음(Cucchi 2017/2024/2025 RCT), pooled 수직 획득 3.36 mm(Sabri 2024)~4.05 mm(N

- `clear-aligner-class-ii-iii-expansion-overview` [overviews] (SOFT→zhang-2025-clear-aligner-based-multidisciplinary, 'Unlike' · 다름)
  - **근거 문장**: Unlike Class II, where SR+MA-level evidence exists (axis 2), the wiki's Class III aligner evidence started from two single case reports bracketing the age spectrum and has since gained a narrative-review umbrella plus its first controlled comparative studies. In an **adult**, [[orthodontics/clear-aligner/zhang-2025-clear-aligner-based-multidisciplinary]] (n=1, 28-year-old, skeletal Class III just 
  - ▸ 출발(`clear-aligner-class-ii-iii-expansion-overview`) 세줄: 이 하위 종합은 모체 투명교정 종합의 골격 교정·확장 절을 담는다: Class II(구치 원심이동과 하악전방이동), Class III(위장술과 성장 조절), 상악 확장. 근거는 Class II 하악전방이동 장치에서 가장 강하고(SR+MA 3편), Class III는 증례 수준이며(분야 전체 기저선 86%가 4–5등급), 확장은 부위별 예측성 약 65–81%로 정량화된다. 확장은 주로 치아성이고, Class III는 동의서에서 증례 수준으로 설명하며, 예측성 수치는 보장치가 아니라 계획용 기준치로 
  - ▸ 대상(`zhang-2025-clear-aligner-based-multidisciplinary`) 세줄: 증례보고, n=1, 28세 성인 여성 골격성 Class III 부정교합(Wits −4.92mm, Holdaway angle 11°, 기능적 요소를 동반한 완전 Class III 구치 관계) — 투명교정(Invisalign) + 보철·임플란트를 통합한 다학제 비발치·비수술 camouflage 치료. 하악전치 함입·설측경사 + 상악전치 순측경사(U1-SN 99.17°→109.74°, L1-MP 96.37°→88.08°)를 통한 교합거상, Class III 고무줄, 구치부 교합면 부착물(bite ram

- `clear-aligner-class-ii-iii-expansion-overview` [overviews] (AMBIG→ye-2025-combined-use-of-miniscrews, 'Unlike' · 다름)
  - **근거 문장**: Unlike Class II, where SR+MA-level evidence exists (axis 2), the wiki's Class III aligner evidence started from two single case reports bracketing the age spectrum and has since gained a narrative-review umbrella plus its first controlled comparative studies. In an **adult**, [[orthodontics/clear-aligner/zhang-2025-clear-aligner-based-multidisciplinary]] (n=1, 28-year-old, skeletal Class III just 
  - ▸ 출발(`clear-aligner-class-ii-iii-expansion-overview`) 세줄: 이 하위 종합은 모체 투명교정 종합의 골격 교정·확장 절을 담는다: Class II(구치 원심이동과 하악전방이동), Class III(위장술과 성장 조절), 상악 확장. 근거는 Class II 하악전방이동 장치에서 가장 강하고(SR+MA 3편), Class III는 증례 수준이며(분야 전체 기저선 86%가 4–5등급), 확장은 부위별 예측성 약 65–81%로 정량화된다. 확장은 주로 치아성이고, Class III는 동의서에서 증례 수준으로 설명하며, 예측성 수치는 보장치가 아니라 계획용 기준치로 

- `clear-aligner-class-ii-iii-expansion-overview` [overviews] (SOFT→serafin-2026-invisalign-first-mixed-dentition-expansion-sr-ma, 'unlike' · 다름)
  - **근거 문장**: The first SR+MA specific to **Invisalign First mixed-dentition expansion** provides pooled predictability benchmarks: [[orthodontics/clear-aligner/serafin-2026-invisalign-first-mixed-dentition-expansion-sr-ma]] (9 studies; PROSPERO) found maxillary expansion predictability of **65%** and mandibular of **71%**, with notably **no dose-response between the amount of planned expansion and achieved pre
  - ▸ 출발(`clear-aligner-class-ii-iii-expansion-overview`) 세줄: 이 하위 종합은 모체 투명교정 종합의 골격 교정·확장 절을 담는다: Class II(구치 원심이동과 하악전방이동), Class III(위장술과 성장 조절), 상악 확장. 근거는 Class II 하악전방이동 장치에서 가장 강하고(SR+MA 3편), Class III는 증례 수준이며(분야 전체 기저선 86%가 4–5등급), 확장은 부위별 예측성 약 65–81%로 정량화된다. 확장은 주로 치아성이고, Class III는 동의서에서 증례 수준으로 설명하며, 예측성 수치는 보장치가 아니라 계획용 기준치로 
  - ▸ 대상(`serafin-2026-invisalign-first-mixed-dentition-expansion-sr-ma`) 세줄: 혼합치열 Invisalign First 확장 SR+MA (PROSPERO 등록, 9편 포함/8편 메타분석); 상악·하악 따로 비율 메타분석(로짓 스케일 이항 모델); ROBINS-I·GRADE 평가. 상악 예측성(predictability) 65%(GRADE 낮음; 범위: 영구대구치 58%~유견치 70%), 하악 71%(GRADE 보통; 유견치 75% 최고); 예정확장량과 달성 예측성 간 상관·회귀 모두 유의하지 않음. Invisalign First는 혼합치열 확장에서 중등도 예측성 — 하악·전치

- `platform-switching-marginal-bone-preservation-synthesis` [overviews] (SOFT→terzioglu-2024-supracrestal-height-marginal-bone-level-crestal-subcrestal, 'disagree' · 불일치)
  - **근거 문장**: **Thin mucosa nullifies the PS advantage.** [[implants/mbl/linkevicius-2015-vertical-soft-tissue-thickness-crestal-bone-platform-switching]] (80 PS implants, abstract-only) found 1-year MBL of 1.17 mm at mucosa ≤2 mm versus 0.21 mm at >2 mm (p<0.001). [[implants/mbl/terzioglu-2024-supracrestal-height-marginal-bone-level-crestal-subcrestal]] (80 implants, RCT, abstract-only; see § STH × Placement D
  - ▸ 출발(`platform-switching-marginal-bone-preservation-synthesis`) 세줄: 플랫폼 스위칭(Platform Switching, PLS)과 변연골 소실(MBL) 관련 39편 종합(용어를 최초 명명한 2006년 origin 논문 포함) — SR+MA 3편(Strietzel 2015, 22편: PS 0.49mm vs PM 1.01mm; Di Girolamo 2016, 15 RCT/1,439개: 포함연구 중 PM이 더 나은 연구 0편; Juan-Montesinos 2022, 9편/937개: MD 0.255mm, p<0.05), 전문가 합의보고서 1편(Schwarz 2013, Ca
  - ▸ 대상(`terzioglu-2024-supracrestal-height-marginal-bone-level-crestal-subcrestal`) 세줄: 무작위 대조 임상시험 (환자 34명, 플랫폼 스위칭(PS, Platform Switching) 후방 임플란트 80개): 초치조정 조직 높이(STH, Supracrestal Tissue Height; ≤2mm vs >2mm) × 식립 위치(치조정 vs 하방)에 따른 변연골 수준 변화(ΔMBC) 비교. 평균 STH는 A군 1.65mm, B군 3.11mm; T0–T1(6개월)에 A-I군(얇은 STH+치조정)이 B-I군보다 근심측 ΔMBC가 유의하게 컸고, STH >2mm에서는 식립 위치 간 ΔMBC 차

- `platform-switching-marginal-bone-preservation-synthesis` [overviews] (AMBIG→linkevicius-2015-vertical-soft-tissue-thickness-crestal-bone-platform-switching, 'disagree' · 불일치)
  - **근거 문장**: **Thin mucosa nullifies the PS advantage.** [[implants/mbl/linkevicius-2015-vertical-soft-tissue-thickness-crestal-bone-platform-switching]] (80 PS implants, abstract-only) found 1-year MBL of 1.17 mm at mucosa ≤2 mm versus 0.21 mm at >2 mm (p<0.001). [[implants/mbl/terzioglu-2024-supracrestal-height-marginal-bone-level-crestal-subcrestal]] (80 implants, RCT, abstract-only; see § STH × Placement D
  - ▸ 출발(`platform-switching-marginal-bone-preservation-synthesis`) 세줄: 플랫폼 스위칭(Platform Switching, PLS)과 변연골 소실(MBL) 관련 39편 종합(용어를 최초 명명한 2006년 origin 논문 포함) — SR+MA 3편(Strietzel 2015, 22편: PS 0.49mm vs PM 1.01mm; Di Girolamo 2016, 15 RCT/1,439개: 포함연구 중 PM이 더 나은 연구 0편; Juan-Montesinos 2022, 9편/937개: MD 0.255mm, p<0.05), 전문가 합의보고서 1편(Schwarz 2013, Ca

- `gothic-arch-jaw-relation-recording-overview` [overviews] (SOFT→thakur-2012-a-comparative-evaluation-of-static, 'disagree' · 불일치)
  - **근거 문장**: - [[complete-denture/thakur-2012-a-comparative-evaluation-of-static]] — n=28: static wax vs extraoral GAT CR coincide only 7.14% (wax anterior 71.42%), HCG higher but ns, Woelfel no difference → position disagreement ≠ clinical difference; abstract-only; extends Singh 2026
  - ▸ 출발(`gothic-arch-jaw-relation-recording-overview`) 세줄: 고딕아치(arrow-point) 트레이싱과 수평 악간관계(중심위) 기록 18편 종합 — **재현성 위계**: 디지털 고딕아치 ~0.98·체위무관 > 턱끝유도 0.79·앙와위 신뢰 > 삼킴 0.62·직립 한정(Bhagat 2025); 양손조작 ≥ 턱끝유도(de Moraes Melo Neto 2021 SR). 그 SR이 스스로 지목한 공백(도해법 정면비교·무치악 부재)을 같은 그룹의 de Sousa Ervolino 2023이 무치악 12명·3계열 4기법으로 메웠고, **연하법이 최약**이라는 결론이 
  - ▸ 대상(`thakur-2012-a-comparative-evaluation-of-static`) 세줄: 완전 무치악 환자 28명 임상 비교연구 — 중심위(Centric Relation, CR)와 수평과로각(Horizontal Condylar Guidance, HCG)을 교합간 왁스(정적)와 구외 고딕아치 트레이싱(기능적)으로 기록하고 Woelfel 주관 평가로 완전의치를 평가. 두 방법의 CR 일치는 7.14%뿐이며, 왁스 CR은 고딕 CR보다 전방 71.42%·후방 21.43%; 고딕아치 HCG는 양측 모두 평균적으로 더 높았으나 유의하지 않음(P>0.05). Woelfel 주관 평가는 모든 항목

- `oral-microbiome-biofilm-dysbiosis-synthesis` [overviews] (HIGH-no-target, '반박' · 반박)
  - **근거 문장**: 구강 미생물·바이오필름 논문 42편 통합(2026-12-21 thesis 갱신; Socransky 1998 complex paradigm + Costerton 1999 biofilm paradigm 2개 historical foundation 포함): 3축 — ①매트릭스(EPS/matrixome): glucan이 caries 바이오필름 핵심 virulence, 국소 산성 미세환경(pH 4.5–5.5) 2시간 이상 지속; ②생태(microbiome): ~1,000종·부위당 ~50종, 건강=generalist·질환=specialist(Baker 2024가 종수준 biogeography로 정밀화); ③병인(dysbiosis): 치주염은 keystone pathogen P. gingivalis(<0.01%)가 주도
  - ▸ 출발(`oral-microbiome-biofilm-dysbiosis-synthesis`) 세줄: 구강 미생물·바이오필름 논문 42편 통합(2026-12-21 thesis 갱신; Socransky 1998 complex paradigm + Costerton 1999 biofilm paradigm 2개 historical foundation 포함): 3축 — ①매트릭스(EPS/matrixome): glucan이 caries 바이오필름 핵심 virulence, 국소 산성 미세환경(pH 4.5–5.5) 2시간 이상 지속; ②생태(microbiome): ~1,000종·부위당 ~50종, 건강=gener

- `oral-microbiome-biofilm-dysbiosis-synthesis` [overviews] (SOFT→kniha-2026-zirconia-titanium-microbial-anterior-rct, 'whereas' · 반면(대조))
  - **근거 문장**: - [[implants/surface/kniha-2026-zirconia-titanium-microbial-anterior-rct]] [rct] — split-mouth RCT (n=20, 12 months): zirconia implants had higher alpha diversity than titanium, whereas beta diversity did not differ. Supragingival samples only.
  - ▸ 출발(`oral-microbiome-biofilm-dysbiosis-synthesis`) 세줄: 구강 미생물·바이오필름 논문 42편 통합(2026-12-21 thesis 갱신; Socransky 1998 complex paradigm + Costerton 1999 biofilm paradigm 2개 historical foundation 포함): 3축 — ①매트릭스(EPS/matrixome): glucan이 caries 바이오필름 핵심 virulence, 국소 산성 미세환경(pH 4.5–5.5) 2시간 이상 지속; ②생태(microbiome): ~1,000종·부위당 ~50종, 건강=gener
  - ▸ 대상(`kniha-2026-zirconia-titanium-microbial-anterior-rct`) 세줄: 분할구 무작위대조시험 (Split-mouth RCT, n=20명 완전무치악 하악, 12개월, 16S rRNA 시퀀싱): 지르코니아 (Straumann PURE)와 티타늄 SLactive 오버덴처 임플란트의 상부치은 미생물상 비교(3·6·12개월). 12개월 시점 지르코니아에서 알파 다양성 유의하게 높음(p<0.05), Actinobacteria·레드 컴플렉스 병원균 감소 경향; 베타 다양성 (Beta Diversity)은 두 재료 간 유의한 차이 없음(PERMANOVA NS). 치은연상 샘플링만 

- `cr-co-micp-measurement-chain-verification-overview` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: | Rani 2024 | In vitro (JPBS 3-pp supplement) | 10 records/material, mock prep 46-48 | record **material** | Aluwax 0.939 vs polyether (Ramitec) 0.136, PVS 0.152–0.165 deviation from control — wax ≈6× worse; F(4,45)=261.5, p<0.001; **but** the 3 elastomers are indistinguishable (p=0.90–0.99), contradicting the paper's own "polyether is best"; **unit never stated** |
  - ▸ 출발(`cr-co-micp-measurement-chain-verification-overview`) 세줄: 이 하위 종합은 모체 CR/CO-MIP 종합의 측정 사슬 단락과 기록·검증 표를 담는다. 2 mm 기준은 손 조작, 기록 재료, 장착, 접촉 검증이 그보다 훨씬 작은 오차를 가진다는 전제에서만 의미가 있고, 그 기준을 통과하는 링크는 손 조작 하나뿐이다. 검증 기준인 교합지 자체가 부정확하고 교합 조정은 효과가 없으므로, CR–MIP 편차는 치료 지시가 아니라 진단 정보다.

- `abutment-emergence-profile-peri-implant-tissue-overview` [overviews] (HIGH-no-target, '뒤집' · 뒤집음)
  - **근거 문장**: > - 분리 축 — 초기 단독 RCT는 무효, 두 SR+MA는 유의 이득: Ríos-Santos 2020(단일 RCT, 231개 임플란트)에서는 원-어버트먼트-원-타임(OAOT, One-Abutment-One-Time) vs 반복 분리 MBL 유의차 없음(0.36 vs 0.48 mm, NS). 그러나 최근 **두 SR+MA가 방향을 뒤집었다** — Abayov 2026(7편 RCT, 645개, 플랫폼 스위칭(PS, Platform Switching)+원뿔 연결(Conical Connection) 제한): MD −0.23 mm(95% CI −0.44 to −0.02, **유의**); Nunes 2025(11편 RCT, 821개): 6·12개월 수직 골소실 감소, 단 저자들은 임상적으로 유의하지 않을 수 있다고
  - ▸ 출발(`abutment-emergence-profile-peri-implant-tissue-overview`) 세줄: 31편 종합: 출현윤곽 형태·각도, 지대주 표면, 분리 횟수, 맞춤형 치유지대주, 디지털 윤곽 전달에 더해 (2026-11-21) 치은/점막 정점 (Zenith) 목표와 임플란트-지대주 연결부 축까지 7개 레버를 SR+MA·RCT·코호트·단면·전임상·술식 근거로 평가. 형태·각도가 여전히 가장 강한 레버(볼록 퇴축 OR 12.69, 볼록 주위염 RR 2.32, EA >30° MBL +0.19 mm, 개 모델 80° vs 20° ~4배)이고 높이 ≥2 mm가 각도 패널티를 완충; RCT 한정 SR+

- `abutment-emergence-profile-peri-implant-tissue-overview` [overviews] (HIGH-no-target, 'overturn' · 결론 뒤집음)
  - **근거 문장**: **Updated evidence — two SR+MAs overturn the "no bone benefit" conclusion for PS+conical implants.** Abayov 2026 (SR+MA, 7 RCTs, 645 implants, 2020–2024 studies; restricted to platform-switched + conical-connection implants) found a pooled MBL difference of **MD −0.23 mm (95% CI −0.44 to −0.02)** in favor of OAOT — the first SR+MA to demonstrate a statistically significant OAOT bone benefit. Heter
  - ▸ 출발(`abutment-emergence-profile-peri-implant-tissue-overview`) 세줄: 31편 종합: 출현윤곽 형태·각도, 지대주 표면, 분리 횟수, 맞춤형 치유지대주, 디지털 윤곽 전달에 더해 (2026-11-21) 치은/점막 정점 (Zenith) 목표와 임플란트-지대주 연결부 축까지 7개 레버를 SR+MA·RCT·코호트·단면·전임상·술식 근거로 평가. 형태·각도가 여전히 가장 강한 레버(볼록 퇴축 OR 12.69, 볼록 주위염 RR 2.32, EA >30° MBL +0.19 mm, 개 모델 80° vs 20° ~4배)이고 높이 ≥2 mm가 각도 패널티를 완충; RCT 한정 SR+

- `abutment-emergence-profile-peri-implant-tissue-overview` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: - **Calazans Neto 2026 does not move the shape thesis (full-text re-appraisal).** Its pooled comparisons are concave/curved vs linear/cylindrical only, imprecise (MBL CI −0.55 to +0.06 SMD), and internally inconsistent (abstract vs results, study citations, a duplicated table row, GRADE). It contains no pooled convex-vs-concave estimate, so neither "avoid convex" (Siegenthaler RCT, Atieh SR+MA) no
  - ▸ 출발(`abutment-emergence-profile-peri-implant-tissue-overview`) 세줄: 31편 종합: 출현윤곽 형태·각도, 지대주 표면, 분리 횟수, 맞춤형 치유지대주, 디지털 윤곽 전달에 더해 (2026-11-21) 치은/점막 정점 (Zenith) 목표와 임플란트-지대주 연결부 축까지 7개 레버를 SR+MA·RCT·코호트·단면·전임상·술식 근거로 평가. 형태·각도가 여전히 가장 강한 레버(볼록 퇴축 OR 12.69, 볼록 주위염 RR 2.32, EA >30° MBL +0.19 mm, 개 모델 80° vs 20° ~4배)이고 높이 ≥2 mm가 각도 패널티를 완충; RCT 한정 SR+

- `nsaid-osseointegration-impairment-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: > - 핵심 명제: 비스테로이드소염제(Non-Steroidal Anti-Inflammatory Drug, NSAID)의 임플란트 골유착(Osseointegration) 저해는 **근거 층위마다 신호 강도가 다르다** — 세포·동물에선 뚜렷하나 인체 임상에선 약하고 상충한다. 10편(SR+메타분석 2·SR 3(우산고찰 1 포함)·서술적 고찰 1·RCT 1·후향 EMR 연구 2·동물 1)을 근거 사다리로 재배열.
  - ▸ 출발(`nsaid-osseointegration-impairment-overview`) 세줄: 10편(SR+메타분석 2·SR 3(우산고찰 1 포함)·서술적 고찰 1·파일럿 RCT 1·후향 EMR 연구 2·동물 1) 종합: NSAID의 골유착 저해 신호는 in vitro·동물에선 강하나 인체 임상에선 약하고 상충한다 — 근거 사다리로 재배열. 기전상 COX-2 억제가 초기 임플란트 주위 골형성에 필요한 PGE2를 낮추며, 범인은 COX-2(COX-1 억제는 무해), 효과는 용량·기간·선택성 의존(동물서 장기·고용량 COX-2만 저해); 인체 층위는 갈린다 — 49,997 임플란트 코호트는 i

- `nsaid-osseointegration-impairment-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: > - **치과 술후 진통제 결정**: ①아세트아미노펜(Acetaminophen)을 기본 축으로(경로 무관·무저해) → ②NSAID는 **선제 1회분 + 단기(3–7일)·최저용량**까지는 통증 근거가 지지하고 저해 근거는 없다(자매 오버뷰의 "≤48시간"은 이보다 보수적인 운영값으로, 시험된 임계값이 아니다 — 아래 Results 참조) → ③경계선은 **만성·장기 상용**과 **선택적 COX-2 억제제**이지 술후 단기 코스가 아니다 → ④위험군(고령·당뇨·골다공증·골질 불량·즉시부하)일수록 보수적. 근거강도: 기전·용량축 = 강, 인체 인과 = 약(상충).
  - ▸ 출발(`nsaid-osseointegration-impairment-overview`) 세줄: 10편(SR+메타분석 2·SR 3(우산고찰 1 포함)·서술적 고찰 1·파일럿 RCT 1·후향 EMR 연구 2·동물 1) 종합: NSAID의 골유착 저해 신호는 in vitro·동물에선 강하나 인체 임상에선 약하고 상충한다 — 근거 사다리로 재배열. 기전상 COX-2 억제가 초기 임플란트 주위 골형성에 필요한 PGE2를 낮추며, 범인은 COX-2(COX-1 억제는 무해), 효과는 용량·기간·선택성 의존(동물서 장기·고용량 COX-2만 저해); 인체 층위는 갈린다 — 49,997 임플란트 코호트는 i

- `nsaid-osseointegration-impairment-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: 10편(SR+메타분석 2·SR 3(우산고찰 1 포함)·서술적 고찰 1·파일럿 RCT 1·후향 EMR 연구 2·동물 1) 종합: NSAID의 골유착 저해 신호는 in vitro·동물에선 강하나 인체 임상에선 약하고 상충한다 — 근거 사다리로 재배열.
  - ▸ 출발(`nsaid-osseointegration-impairment-overview`) 세줄: 10편(SR+메타분석 2·SR 3(우산고찰 1 포함)·서술적 고찰 1·파일럿 RCT 1·후향 EMR 연구 2·동물 1) 종합: NSAID의 골유착 저해 신호는 in vitro·동물에선 강하나 인체 임상에선 약하고 상충한다 — 근거 사다리로 재배열. 기전상 COX-2 억제가 초기 임플란트 주위 골형성에 필요한 PGE2를 낮추며, 범인은 COX-2(COX-1 억제는 무해), 효과는 용량·기간·선택성 의존(동물서 장기·고용량 COX-2만 저해); 인체 층위는 갈린다 — 49,997 임플란트 코호트는 i

- `nsaid-osseointegration-impairment-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: 4. **인체 임상은 약·상충**: ibuprofen 7일 RCT 2편·naproxen 파일럿 RCT는 골유착 지표 비유의(단 과소검정, 점추정 저해 방향) — Kumchai 2025, Luo 2018(Alissa·Sakka). SR 8편 우산고찰도 NSAID에 대해 골유착·실패 변화의 일관된 근거 없음 — D'Ambrosio 2023. 그러나 대규모 후향코호트는 ibuprofen 조기실패 OR 2.29–2.87 — Chatzopoulos 2025. 같은 결과(6개월 내 제거)를 본 두 번째 전국 EMR 연구에서는 NSAID 구매가 유의 상관인자에 들지 않았다 — Basson 2023(초록만, NSAID OR 미보고). [상충: RCT·우산고찰·두 번째 EMR 무영향 vs 단일 코호트 위험신호]
  - ▸ 출발(`nsaid-osseointegration-impairment-overview`) 세줄: 10편(SR+메타분석 2·SR 3(우산고찰 1 포함)·서술적 고찰 1·파일럿 RCT 1·후향 EMR 연구 2·동물 1) 종합: NSAID의 골유착 저해 신호는 in vitro·동물에선 강하나 인체 임상에선 약하고 상충한다 — 근거 사다리로 재배열. 기전상 COX-2 억제가 초기 임플란트 주위 골형성에 필요한 PGE2를 낮추며, 범인은 COX-2(COX-1 억제는 무해), 효과는 용량·기간·선택성 의존(동물서 장기·고용량 COX-2만 저해); 인체 층위는 갈린다 — 49,997 임플란트 코호트는 i

- `nsaid-osseointegration-impairment-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: 5. **노출 축이 층위 상충을 설명한다**: 위험 신호를 낸 코호트의 노출은 **용량·기간·식립 대비 타이밍이 보고되지 않은 상용 NSAID 사용**이고(Chatzopoulos 2025, abstract-only), 저해가 관찰된 동물 실험은 **장기(6주·60일)**였다. **단기 노출을 직접 본 층위(동물 2주·인체 7일 RCT·7일 파일럿)는 예외 없이 무영향**이다. 한편 임플란트·치주 수술 특화 SR+MA는 선제진통의 통증 감소 효과를 지지한다 — Gousias 2025. 즉 두 축은 "단기"에서 충돌하지 않는다. [해석 명제 — 노출 미보고에 근거한 귀속 불가 논증이며, 단기 안전을 입증한 것은 아님]
  - ▸ 출발(`nsaid-osseointegration-impairment-overview`) 세줄: 10편(SR+메타분석 2·SR 3(우산고찰 1 포함)·서술적 고찰 1·파일럿 RCT 1·후향 EMR 연구 2·동물 1) 종합: NSAID의 골유착 저해 신호는 in vitro·동물에선 강하나 인체 임상에선 약하고 상충한다 — 근거 사다리로 재배열. 기전상 COX-2 억제가 초기 임플란트 주위 골형성에 필요한 PGE2를 낮추며, 범인은 COX-2(COX-1 억제는 무해), 효과는 용량·기간·선택성 의존(동물서 장기·고용량 COX-2만 저해); 인체 층위는 갈린다 — 49,997 임플란트 코호트는 i

- `dental-erosion-epidemiology-risk-factors-management-overview` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: **Calcium-enriched acidic beverages**: Chatzidimitriou's 2024 SR+MA (21 in situ RCTs) found calcium-enriched orange juice caused 2.6-fold less enamel surface loss than plain acidic equivalent. Calcium-enriched products effectively neutralize the proton-driven dissolution by saturating the oral fluid with calcium ions near the enamel surface. CPP-ACP chewing gum showed no statistically significant 
  - ▸ 출발(`dental-erosion-epidemiology-risk-factors-management-overview`) 세줄: 11편(SR+MA 6, SR 2, in situ SR+MA 1, 정책 1, GERD SR 1) 종합: ETW 유병률 유치열 35.6%·청소년 37.6%, 일반인구 치아마모 전체 40.8%(I² 99.1%, Salari 2026) — FDI '최대 80%'는 전체 마모의 지역별 상한 보고로 성인 ETW 통합값이 아님; 고위험군은 섭식장애 65%, GERD 54.1%로 급격히 높아져 위험인자 계층화가 필수 — 치과 진료실이 섭식장애·역류 첫 발견 기회. 정량 위험인자: 성인에서 산성식품 OR 2.40

- `antibiotics-comprehensive-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: [확인] Torof 2023 SR+MA: 항생제(약제·시기 무관)가 임플란트 실패 유의 감소(RR 0.31, NNT 32), 그러나 저자는 일상적 투여를 권하지 않고 2 g 용량 근거도 불충분하다고 결론(Momand과는 포함 기준 차이로 상충).
  - ▸ 출발(`antibiotics-comprehensive-overview`) 세줄: 근관치료·치주치료·구강외과·임플란트를 아우르는 24편 종합: 항생제는 전신 증상 동반 감염에만 적응, 염증성 치수염(SIP)에는 금지 (Lockhart 2019 ADA CPG, Tampi 2019 SR+MA). 치주치료 보조 전신 항생제는 CAL 0.3-0.4mm 개선이나 근거 질 "약함" (Botelho 2025 우산형 고찰); 술전 단일 Amoxicillin 2g이 구강외과 표준, 24시간 초과 연장은 AMR만 증가. 약물 선택: Amoxicillin 1차(치명 0.1/million), Cli

- `oral-actinomycosis-infection-overview` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: - Several sources contradict themselves: Valour gives mandibular involvement as about 50% but bone involvement as about 10%; Esteves prints 0.3% for 7 of 218, which is 3.2% [calc]; the Dioguardi review calls OR 0.57 (95% CI 0.32–1.02) significant.
  - ▸ 출발(`oral-actinomycosis-infection-overview`) 세줄: 구강·악안면 방선균 (Actinomyces) 감염 논문 21편(전문 10편, 초록 11편) 종합: 침습성 경안면형, 치근단형, 악골 골수염, 악골괴사. 배양은 50% 넘게 음성(Valour 2014)이고 악골괴사 시료에서는 39예 중 2예만 양성(Brody 2022)이라 특수염색을 포함한 조직검사가 진단을 결정; 경안면형의 52.6%는 발치가 선행(Moghimi 2013). 치료는 원인 제거 + 페니실린 G (Penicillin G) 또는 아목시실린 (Amoxicillin)이며 기간은 형태별로 다

- `conservative-access-cavity-biomechanics-overview` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: Synthesis of 11 papers (9 core, 2 in-vitro added 2026-12) resolving an apparent contradiction in conservative access cavity (CEC) biomechanics: pooled analyses report a significant fracture-resistance advantage for CEC over traditional endodontic cavities (TEC) — SUCRA 51.4% (2nd) vs last, ~562 N difference (Motiwala 2022, 10 molar studies, n=456); SMD 2.61, 95% CI 1.47–3.74, p<0.001 (Mrinalini 20
  - ▸ 출발(`conservative-access-cavity-biomechanics-overview`) 세줄: 논문 11편(네트워크 메타분석 1·쌍대 메타분석 2·체계적 고찰 3·통제 체외연구 3, 2026-12 추가 체외연구 2) 종합 — 보존적 접근와동 (Conservative Endodontic Cavity, CEC) 생역학의 겉보기 모순을 해소: 풀링 분석은 CEC가 전통 접근와동 (Traditional Endodontic Cavity, TEC)보다 파절저항이 유의하게 높다고 보고하는 반면(Motiwala 2022 — 누적순위곡선하면적 (Surface Under the Cumulative Ranki

- `nsaid-hypersensitivity-analgesic-selection-overview` [overviews] (SOFT→nsaid-aspirin-antiplatelet-interaction-overview, 'unlike' · 다름)
  - **근거 문장**: - **Aspirin antiplatelet** — [[overviews/nsaid-aspirin-antiplatelet-interaction-overview]] already flags celecoxib as **not** interfering with low-dose aspirin's cardioprotection (unlike ibuprofen/naproxen). So for a **cardiac patient on low-dose aspirin who is NSAID-hypersensitive**, celecoxib is consistent on both axes — provided the aspirin hypersensitivity itself has been phenotyped (a true as
  - ▸ 출발(`nsaid-hypersensitivity-analgesic-selection-overview`) 세줄: 보고된 "NSAID 알러지"·"아스피린 알러지"는 하나의 진단이 아니라 표현형(phenotype) 질문이다 — 병력 3문항과, 애매하면 경구 아스피린 유발검사로 표현형을 정하고, 그 표현형이 다른 NSAID·선택적 COX-2 억제제·아세트아미노펜 중 무엇이 치과 진통에 안전한지를 결정한다. 결정적 갈림길은 교차반응형(화학적으로 무관한 NSAID 2종 이상 반응, 또는 천식·비용종·만성두드러기 환자의 반응 — COX-1 억제·비IgE 기전으로 모든 강력 COX-1 억제제 금기)과 약물특이형(한 가지
  - ▸ 대상(`nsaid-aspirin-antiplatelet-interaction-overview`) 세줄: 6편(건강인 약력학 RCT 1편, OA+IHD 환자 RCT 1편, 9종 NSAID 인비트로 스크린 1편, 피라졸리논 인비트로 1편, 아스피린 State-of-the-Art 종설 1편, 셀레콕시브 안전성 umbrella SR+MA 1편) 종합: 특정 NSAID는 혈소판 COX-1 소수성 통로를 경쟁적으로 점유해 아스피린의 비가역적 Ser-529/530 아세틸화를 차단함으로써 항혈소판 효과를 소실시킨다. 이 상호작용은 복용 순서 의존적 — 아스피린 먼저(NSAID 2시간 전)면 NSAID가 하루 1회

- `masticatory-muscle-pain-evidence-synthesis-2026` [overviews] (HIGH-no-target, '뒤집' · 뒤집음)
  - **근거 문장**: > - **결론(thesis)**: 24편은 사다리 순서를 뒤집지 않는다 — 능동치료(도수치료(Manual Therapy, MT)·운동·심리행동) 우선, 장치·전기물리는 보조, 보툴리눔독소 A(Botulinum Toxin Type A, BoNT-A)는 불응 시. 바뀌는 것은 **확실성 수준과 개별 모달리티의 등급**이다.
  - ▸ 출발(`masticatory-muscle-pain-evidence-synthesis-2026`) 세줄: 새 사다리가 아닌 업데이트 층: 근육형 저작근 통증 SR/MA/NMA 24편(전문 6·초록만 18)을 기존 TMD overview 4편과 대조 — 능동치료 우선 순서는 확인(MT는 치료 NMA 3편 모두 상위 2위)되나, MFR 전용 GRADE는 낮음이고 스플린트·레이저·건침·BoNT-A는 하향 또는 단서 추가. 핵심 충돌은 진짜 모순이 아니라 비교군·대상군 차이: MT 1위(Al-Moraissi 2021, 위약 대조, ~2018) vs PBM 1위(Zhang 2026, 통상치료 대조, ~2025

- `immediate-vs-delayed-ridge-preservation-timing-overview` [overviews] (SOFT→immediate-implant-infected-sites-decision, 'disagree' · 불일치)
  - **근거 문장**: - **Periapical pathology is not, on the evidence, an absolute contraindication to immediate placement.** Pranckeviciene 2024's SR+MA (6 controlled studies: 5 RCTs + 1 prospective cohort; 271 patients, ~250 implants, 12 months–5 years) found 99.6% survival in sockets with and without periapical pathology after debridement, with no difference in marginal bone level or keratinized-mucosa width (MD 0.
  - ▸ 출발(`immediate-vs-delayed-ridge-preservation-timing-overview`) 세줄: 발치 후 식립 시점 15편 종합: ITI Type 1–4 전반에서 생존율은 대체로 동등(Patel 2023 SR+MA: 즉시 97.4% vs 지연 97.5%, RR 0.99, I²=0%)하므로 결정은 MBL·심미·합병증·치료시간 trade-off로 내린다. IIP vs ARP 직접 비교(Fan 2024, 11 RCT, n=701): IIP가 변연골 보존(대구치 MD −0.41 mm)에 우위이나 술후 합병증 더 많고 PES·실패·폭·만족도는 동등; Tonetti 2017 RCT(n=124)에서 즉시
  - ▸ 대상(`immediate-implant-infected-sites-decision`) 세줄: 21편(SR+MA 4·SR 1·MA 1·전향/비교 5·후향 5·증례/증례군 5; 2015–2026) 합성: 핵심 변수는 '감염 자체'가 아닌 **감염 유형** — 만성 치근단 병변(chronic periapical lesion)은 철저한 소파+항생제 예방 시 비감염 부위와 생존율 동등(RR=0.99, Saijeva 2020; Pranckeviciene 2024 SR+MA); 급성 화농성 농양(acute purulent abscess)은 8–12주 조기식립(Early placement)이 24개월 

- `immediate-vs-delayed-ridge-preservation-timing-overview` [overviews] (HIGH-far→bineviciute-2024-attitudes-surgeons-immediate-implant-survey, 'at odds' · 상충)
  - **근거 문장**: | [[immediate-implant/bineviciute-2024-attitudes-surgeons-immediate-implant-survey]] | cross-sectional | 186 clinicians (Lithuania) | Clinician *belief*, not outcome: 91.7% (oral surgeons) / 96.9% (periodontists) treat a >5 mm periapical lesion as a contraindication — at odds with Pranckeviciene 2024. Socket classification used routinely by only 33.9–43.1%. | cross-sectional |
  - ▸ 출발(`immediate-vs-delayed-ridge-preservation-timing-overview`) 세줄: 발치 후 식립 시점 15편 종합: ITI Type 1–4 전반에서 생존율은 대체로 동등(Patel 2023 SR+MA: 즉시 97.4% vs 지연 97.5%, RR 0.99, I²=0%)하므로 결정은 MBL·심미·합병증·치료시간 trade-off로 내린다. IIP vs ARP 직접 비교(Fan 2024, 11 RCT, n=701): IIP가 변연골 보존(대구치 MD −0.41 mm)에 우위이나 술후 합병증 더 많고 PES·실패·폭·만족도는 동등; Tonetti 2017 RCT(n=124)에서 즉시

- `sinus-lift-technique-timing-sinusitis-overview` [overviews] (HIGH-no-target, '뒤집' · 뒤집음)
  - **근거 문장**: > - 발치 전 변형 측방 거상(Yue 2022, 3년 증례): 잔존 골 1–2 mm가 12–14 mm로 늘었고, 13개월 뒤 발치와 즉시 식립을 했다. 순서를 뒤집는 전략이지만 1례 보고다. [확인]
  - ▸ 출발(`sinus-lift-technique-timing-sinusitis-overview`) 세줄: 이 하위 종합은 모체 측방창 상악동 거상 종합의 술식 변형·시점 절과 부비동염 예방 절을 담는다. 측방과 치조정 접근은 3년 흡수가 같고, 부비동염 위험은 술식 범주보다 세부 기법(예: sinus-slot 관골 임플란트)이 더 크게 좌우한다. 술 전 만성 부비동염이 가장 강한 교정 가능 감염 위험이므로, 선별 → ENT 해부 층위 평가 → 술식 상담 순서로 진행한다.

- `dental-foreign-body-aspiration-ingestion-overview` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: Objects follow the procedure (crowns/bridges, implant components, files, burs; dentures in older emergency patients), and neither sensation nor symptoms establish the route. Airway management is flexible-bronchoscopy-first in pooled adult data (~90%), but two small non-dental series support rigid-first for dental prostheses (Ma: flexible succeeded in 3 of 14; Eliçora: 80% rigid), while Toyama succ
  - ▸ 출발(`dental-foreign-body-aspiration-ingestion-overview`) 세줄: 치과 이물 흡인 (aspiration)·삼킴 (ingestion) 32편 종합. 분모 있는 치과 집계는 2개이며 합치지 않는다: Huh 2022 series (대학 치과병원 방문 100만 건당 14.6건)와 Yang 2025 (특수장애인 치료 57,714건 중 삼킴 10건, 0.017%). 그동안 재인용하던 617건 집계 (Hou 2016)는 이제 원문으로 보유하는데, 체계적 문헌고찰 (systematic review, SR)이 아닌 서술형 리뷰다. Hou 안에서 흡인 비율은 프랑스 기관 자료 8

- `dental-foreign-body-aspiration-ingestion-overview` [overviews] (SOFT→ma-2020-application-of-flexible-fiberoptic-bronchoscopy, 'disagree' · 불일치)
  - **근거 문장**: | Retrospective cohort (non-dental airway) | [[drug/medical-emergencies/ma-2020-application-of-flexible-fiberoptic-bronchoscopy]] | One Chinese hospital, 57 adults, flexible bronchoscopy first-line in all, 2002–2015 | Object-type dependence of flexible success: dental prostheses 3 of 14 vs bone 18/18, food 14/14 | Precise totals: table and text counts disagree (text used); no CT; no comparison gro
  - ▸ 출발(`dental-foreign-body-aspiration-ingestion-overview`) 세줄: 치과 이물 흡인 (aspiration)·삼킴 (ingestion) 32편 종합. 분모 있는 치과 집계는 2개이며 합치지 않는다: Huh 2022 series (대학 치과병원 방문 100만 건당 14.6건)와 Yang 2025 (특수장애인 치료 57,714건 중 삼킴 10건, 0.017%). 그동안 재인용하던 617건 집계 (Hou 2016)는 이제 원문으로 보유하는데, 체계적 문헌고찰 (systematic review, SR)이 아닌 서술형 리뷰다. Hou 안에서 흡인 비율은 프랑스 기관 자료 8
  - ▸ 대상(`ma-2020-application-of-flexible-fiberoptic-bronchoscopy`) 세줄: 중국 단일 병원 후향 연속 사례 (2002–2015): 기도 이물 성인 57명 (14–73세, 평균 39.7세); 뼈 (18건)와 의치 (dental prosthesis, 14건)가 가장 흔한 이물이었고 기침이 가장 흔한 증상 (37명, 64.9%). 1차 연성 기관지내시경 (flexible fiberoptic bronchoscopy)으로 57명 중 42명 (73.7%) 제거; 15명 실패 중 경성 기관지내시경 (rigid bronchoscopy)이 13명 제거, 2명은 개흉술; 의치 14건 중 

- `dental-foreign-body-aspiration-ingestion-overview` [overviews] (SOFT→kalenderian-2022-development-of-an-inventory-of, 'whereas' · 반면(대조))
  - **근거 문장**: [[drug/medical-emergencies/kalenderian-2022-development-of-an-inventory-of]] found ~54% of its 70 unique Aspiration/Ingestion events were aspirations, while every institutional series is overwhelmingly ingestion (Huh 2022 series 37:2; Tiwana 25:1; Yang 10:0). **Inference, not tested by any held paper:** the inventory counts distinct event *descriptions* drawn heavily from published case reports, M
  - ▸ 출발(`dental-foreign-body-aspiration-ingestion-overview`) 세줄: 치과 이물 흡인 (aspiration)·삼킴 (ingestion) 32편 종합. 분모 있는 치과 집계는 2개이며 합치지 않는다: Huh 2022 series (대학 치과병원 방문 100만 건당 14.6건)와 Yang 2025 (특수장애인 치료 57,714건 중 삼킴 10건, 0.017%). 그동안 재인용하던 617건 집계 (Hou 2016)는 이제 원문으로 보유하는데, 체계적 문헌고찰 (systematic review, SR)이 아닌 서술형 리뷰다. Hou 안에서 흡인 비율은 프랑스 기관 자료 8
  - ▸ 대상(`kalenderian-2022-development-of-an-inventory-of`) 세줄: 치과 유해사례 (adverse event) 목록을 다원적으로 구축 (사례보고 182편·270례, FDA MAUDE 1996–2012, 환자 설문 440명, 트리거 도구·차트 리뷰, 포커스 그룹·전문가 인터뷰): 1,086건을 12범주로 분류, 이물 흡인·삼킴 범주에는 고유 사건 70건. 흡인·삼킴 사건의 약 54%가 흡인 (aspiration)이었고, 알려진 출처에서는 이 범주가 가장 드문 축 (약 1%)이었으며, 차트·인터뷰에서 가장 흔한 하위유형은 알레르기 반응·흡인·통증·잘못된 시술. 임상적

- `dental-foreign-body-aspiration-ingestion-overview` [overviews] (HIGH-no-target, 'Contradict' · 반박·충돌)
  - **근거 문장**: **Contradiction — flexible-first vs rigid-first for dental prostheses (unresolved).** For adult airway foreign bodies in general, the held data converge on flexible bronchoscopy first (~90%: Sehgal, Toyama, Fang). For **dental prostheses** they diverge:
  - ▸ 출발(`dental-foreign-body-aspiration-ingestion-overview`) 세줄: 치과 이물 흡인 (aspiration)·삼킴 (ingestion) 32편 종합. 분모 있는 치과 집계는 2개이며 합치지 않는다: Huh 2022 series (대학 치과병원 방문 100만 건당 14.6건)와 Yang 2025 (특수장애인 치료 57,714건 중 삼킴 10건, 0.017%). 그동안 재인용하던 617건 집계 (Hou 2016)는 이제 원문으로 보유하는데, 체계적 문헌고찰 (systematic review, SR)이 아닌 서술형 리뷰다. Hou 안에서 흡인 비율은 프랑스 기관 자료 8

- `dental-foreign-body-aspiration-ingestion-overview` [overviews] (SOFT→ma-2020-application-of-flexible-fiberoptic-bronchoscopy, 'disagree' · 불일치)
  - **근거 문장**: | Radiograph shows an aspirated **dental prosthesis** (crown, bridge, partial denture) | Refer to a centre able to do both flexible **and** rigid bronchoscopy, with rigid immediately available; the held series disagree on which to try first | Low (↓ from Moderate for this subgroup: Ma flexible 3 of 14 and Eliçora 80% rigid vs Toyama 92.9% flexible in a prosthesis-dominated cohort; all small, retro
  - ▸ 출발(`dental-foreign-body-aspiration-ingestion-overview`) 세줄: 치과 이물 흡인 (aspiration)·삼킴 (ingestion) 32편 종합. 분모 있는 치과 집계는 2개이며 합치지 않는다: Huh 2022 series (대학 치과병원 방문 100만 건당 14.6건)와 Yang 2025 (특수장애인 치료 57,714건 중 삼킴 10건, 0.017%). 그동안 재인용하던 617건 집계 (Hou 2016)는 이제 원문으로 보유하는데, 체계적 문헌고찰 (systematic review, SR)이 아닌 서술형 리뷰다. Hou 안에서 흡인 비율은 프랑스 기관 자료 8
  - ▸ 대상(`ma-2020-application-of-flexible-fiberoptic-bronchoscopy`) 세줄: 중국 단일 병원 후향 연속 사례 (2002–2015): 기도 이물 성인 57명 (14–73세, 평균 39.7세); 뼈 (18건)와 의치 (dental prosthesis, 14건)가 가장 흔한 이물이었고 기침이 가장 흔한 증상 (37명, 64.9%). 1차 연성 기관지내시경 (flexible fiberoptic bronchoscopy)으로 57명 중 42명 (73.7%) 제거; 15명 실패 중 경성 기관지내시경 (rigid bronchoscopy)이 13명 제거, 2명은 개흉술; 의치 14건 중 

- `dental-foreign-body-aspiration-ingestion-overview` [overviews] (AMBIG→elicora-2023-tracheobronchial-tooth-dental-prosthesis-aspirations, 'disagree' · 불일치)
  - **근거 문장**: | Radiograph shows an aspirated **dental prosthesis** (crown, bridge, partial denture) | Refer to a centre able to do both flexible **and** rigid bronchoscopy, with rigid immediately available; the held series disagree on which to try first | Low (↓ from Moderate for this subgroup: Ma flexible 3 of 14 and Eliçora 80% rigid vs Toyama 92.9% flexible in a prosthesis-dominated cohort; all small, retro
  - ▸ 출발(`dental-foreign-body-aspiration-ingestion-overview`) 세줄: 치과 이물 흡인 (aspiration)·삼킴 (ingestion) 32편 종합. 분모 있는 치과 집계는 2개이며 합치지 않는다: Huh 2022 series (대학 치과병원 방문 100만 건당 14.6건)와 Yang 2025 (특수장애인 치료 57,714건 중 삼킴 10건, 0.017%). 그동안 재인용하던 617건 집계 (Hou 2016)는 이제 원문으로 보유하는데, 체계적 문헌고찰 (systematic review, SR)이 아닌 서술형 리뷰다. Hou 안에서 흡인 비율은 프랑스 기관 자료 8

- `dental-foreign-body-aspiration-ingestion-overview` [overviews] (AMBIG→toyama-2026-bronchoscopic-removal-of-lower-airway, 'disagree' · 불일치)
  - **근거 문장**: | Radiograph shows an aspirated **dental prosthesis** (crown, bridge, partial denture) | Refer to a centre able to do both flexible **and** rigid bronchoscopy, with rigid immediately available; the held series disagree on which to try first | Low (↓ from Moderate for this subgroup: Ma flexible 3 of 14 and Eliçora 80% rigid vs Toyama 92.9% flexible in a prosthesis-dominated cohort; all small, retro
  - ▸ 출발(`dental-foreign-body-aspiration-ingestion-overview`) 세줄: 치과 이물 흡인 (aspiration)·삼킴 (ingestion) 32편 종합. 분모 있는 치과 집계는 2개이며 합치지 않는다: Huh 2022 series (대학 치과병원 방문 100만 건당 14.6건)와 Yang 2025 (특수장애인 치료 57,714건 중 삼킴 10건, 0.017%). 그동안 재인용하던 617건 집계 (Hou 2016)는 이제 원문으로 보유하는데, 체계적 문헌고찰 (systematic review, SR)이 아닌 서술형 리뷰다. Hou 안에서 흡인 비율은 프랑스 기관 자료 8

- `dental-foreign-body-aspiration-ingestion-overview` [overviews] (AMBIG→huh-2022-foreign-body-aspirations-in-dental, 'disagree' · 불일치)
  - **근거 문장**: | Radiograph shows an aspirated **dental prosthesis** (crown, bridge, partial denture) | Refer to a centre able to do both flexible **and** rigid bronchoscopy, with rigid immediately available; the held series disagree on which to try first | Low (↓ from Moderate for this subgroup: Ma flexible 3 of 14 and Eliçora 80% rigid vs Toyama 92.9% flexible in a prosthesis-dominated cohort; all small, retro
  - ▸ 출발(`dental-foreign-body-aspiration-ingestion-overview`) 세줄: 치과 이물 흡인 (aspiration)·삼킴 (ingestion) 32편 종합. 분모 있는 치과 집계는 2개이며 합치지 않는다: Huh 2022 series (대학 치과병원 방문 100만 건당 14.6건)와 Yang 2025 (특수장애인 치료 57,714건 중 삼킴 10건, 0.017%). 그동안 재인용하던 617건 집계 (Hou 2016)는 이제 원문으로 보유하는데, 체계적 문헌고찰 (systematic review, SR)이 아닌 서술형 리뷰다. Hou 안에서 흡인 비율은 프랑스 기관 자료 8

- `dental-foreign-body-aspiration-ingestion-overview` [overviews] (HIGH-no-target, 'Contradict' · 반박·충돌)
  - **근거 문장**: ## 7. Contradictions and caveats
  - ▸ 출발(`dental-foreign-body-aspiration-ingestion-overview`) 세줄: 치과 이물 흡인 (aspiration)·삼킴 (ingestion) 32편 종합. 분모 있는 치과 집계는 2개이며 합치지 않는다: Huh 2022 series (대학 치과병원 방문 100만 건당 14.6건)와 Yang 2025 (특수장애인 치료 57,714건 중 삼킴 10건, 0.017%). 그동안 재인용하던 617건 집계 (Hou 2016)는 이제 원문으로 보유하는데, 체계적 문헌고찰 (systematic review, SR)이 아닌 서술형 리뷰다. Hou 안에서 흡인 비율은 프랑스 기관 자료 8

- `emergence-angle-threshold-context-dependence-overview` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: A focused synthesis of eleven papers asking why the same "30° emergence-angle rule" produces significant, null, and even contradictory results across the literature: the threshold is not one number but an interaction of measurement depth, reference point, vertical implant position, abutment height, implant design and prosthesis type.
  - ▸ 출발(`emergence-angle-threshold-context-dependence-overview`) 세줄: "출현각도 30°"가 왜 연구마다 유의·무의미·상반으로 갈리는지를 11편으로 좁혀 본 종합 — 역치는 단일 숫자가 아니라 **측정 깊이·기준점·식립 깊이·지대주 높이·임플란트 형태·보철 유형의 상호작용**이다. 골정·플랫폼 기준에서는 접합부 0–2 mm에서만 각도–골소실 상관이 유의하고(Han 2025: 34°/28°→33°/20°;Nam 2025: 0–1·1–2 mm만), 골하 식립을 플랫폼 기준으로 재면 2–3 mm까지 확장된다. 실제 위험 집합은 **골수준 임플란트 + 짧은 지대주(<2 mm

- `emergence-angle-threshold-context-dependence-overview` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: The apparent contradiction inside this paper is the most useful part of the synthesis. In the logistic model for **any** MBL > 0 mm, TmAH was the only significant covariate (OR 0.63 per 1 mm, 95% CI 0.46–0.85, p=0.003) and REA was null (OR 0.99, p=0.991;interaction p=0.276). In the linear model for **amount** of MBL, the angle mattered — but only in the short-abutment stratum. So "angle is harmles
  - ▸ 출발(`emergence-angle-threshold-context-dependence-overview`) 세줄: "출현각도 30°"가 왜 연구마다 유의·무의미·상반으로 갈리는지를 11편으로 좁혀 본 종합 — 역치는 단일 숫자가 아니라 **측정 깊이·기준점·식립 깊이·지대주 높이·임플란트 형태·보철 유형의 상호작용**이다. 골정·플랫폼 기준에서는 접합부 0–2 mm에서만 각도–골소실 상관이 유의하고(Han 2025: 34°/28°→33°/20°;Nam 2025: 0–1·1–2 mm만), 골하 식립을 플랫폼 기준으로 재면 2–3 mm까지 확장된다. 실제 위험 집합은 **골수준 임플란트 + 짧은 지대주(<2 mm

- `vital-pulp-therapy-decision-ladder` [overviews] (HIGH-no-target, '뒤집' · 뒤집음)
  - **근거 문장**: > - **연령 신호의 반대 자료**: Li 2026 DPC RCT(성인 ≥18세, n=120)는 연령을 비유의 예측인자로 보고 — 단 단일 RCT·연령 검정용 설계 아님·Moretto 검색 기간 이후 출판이라 풀링 추정치를 뒤집지 못한다. 치수절단술 쪽은 umbrella review(Mtalsi 2026, 근거 질 낮음)도 "연령 효과 입증 안 됨"으로 일치. 임상 해석(이 페이지의 추론): 40세 이상에서 DPC 선택 시 낮은 성공 오즈를 동의 설명에 포함; 다만 **같은 연령대 안에서 DPC→치수절단술 전환이 결과를 개선한다는 자료는 없다**.
  - ▸ 출발(`vital-pulp-therapy-decision-ladder`) 세줄: 22편 종합(7 SR+MA/NMA, 4 RCT, 1 consensus, 1 전향, 1 in-vitro, 1 사람 조직형태계측, 7 서술[강의 1 포함]): Biodentine·MTA 1차 재료(DPC에서 Ca(OH)₂ 대비 OR 4.41·3.02; SUCRA: Biodentine > MTA > TheraCal > Ca(OH)₂); Ca(OH)₂는 어떤 VPT 술식에서도 1차 재료 비권장(MTA 대비 2.3–2.5배 실패율; Komora 2024). 전체 VPT 성공률 >93%(Elmsmari 20

- `implant-placement-drilling-torque-compression-overview` [overviews] (HIGH-no-target, '반박' · 반박)
  - **근거 문장**: > - **치유챔버 거시형태 (Healing Chamber Macrogeometry)**: 동일 골절개에서 치유챔버 디자인이 IT를 29% 낮춤(5.70 vs 8.01 Ncm)에도 21일 후 중간·심부 골-임플란트 접촉률 (BIC)이 유의하게 높음 — C2 59.30% vs 40.30%, C3 42.10% vs 17.90% (Gehrke 2026 토끼 경골). **낮은 IT = 나쁜 결과'라는 직관을 반박** — IT와 BIC가 해리될 수 있음.
  - ▸ 출발(`implant-placement-drilling-torque-compression-overview`) 세줄: 13편 종합 — 핵심 7편(증례+문헌고찰 1·in vitro 2·전임상 in vivo 1·내러티브 리뷰 3) + 피질골 감압 6편(Axis 7; 2026-12-01 5편 + 2026-12-12 오버드릴링 RCT 1편): 골 압박 괴사는 35-50 Ncm에서도 D2 골+프리태핑 없음+언더사이즈 드릴링 조합에서 발생 가능하며 조직학적으로 확인(Ramesh 2024); 드릴링 프로토콜이 IT를 골밀도별로 고도 유의하게 변화시키나 D4에서는 효과 소진(Stoilov 2025); 치유챔버 거시형태는 IT 

- `osteotomy-cooling-delivery-route-risk-quantification-overview` [overviews] (HIGH-no-target, '반박' · 반박)
  - **근거 문장**: > - **관주 유무는 이분법이 아니라 최대 효과 크기**: 소 늑골 피질골 확장 골삭제 120편(Paeßens 2025, 열화상 계면 측정)에서 **관주 없음의 OR 177.5**(임계온도 ≥47°C), 확장 단계 Δ1.4 vs Δ0.8 mm는 OR 9.9, 속도 +400 rpm당 OR 4.9. 200 rpm 무관주도 시편의 80~100%가 47°C 초과 → "저속이면 무관주도 안전"은 다시 반박됨(Gökçe-Uçkun 2025와 같은 방향).
  - ▸ 출발(`osteotomy-cooling-delivery-route-risk-quantification-overview`) 세줄: 선행 overview의 "차가운 관주가 1순위"를 넘어 **냉각을 어떻게 전달하는가, 냉각이 있을 때 무엇이 남는가**를 그 이후 추가된 6편으로 정리한다. 관주 부재의 효과가 압도적(열화상 확장 골삭제 120편, ≥47°C OR 177.5; Paeßens 2025)이고, 관주 *경로*가 새 변수(가이드 내부 채널 3.50 vs 외부 9.48 vs 무관주 31.41°C, 고형 레진; Shobair 2026)이며, 펠티어 건식 냉각이 소 늑골에서 식염수보다 낮은 ΔT(2.00 vs 5.45°C)와 

- `osteotomy-cooling-delivery-route-risk-quantification-overview` [overviews] (HIGH-no-target, '뒤집' · 뒤집음)
  - **근거 문장**: > - **깊이 효과의 방향은 관주 유무로 뒤집힌다 (본 페이지 해석, 가설)**: 무관주에서는 얕은 피질에서 최고(Sener: 3 mm 50.9°C vs 12 mm 38.1°C), 관주가 있으면 최고점이 깊은 쪽(Tur 2026: 무냉각 3–4.5 mm → 관주 시 6–9 mm)으로 이동. 관주가 피질 입구는 식히지만 깊은 와위까지는 덜 닿는다는 설명과 부합하나, 이를 직접 검증한 논문은 없다.
  - ▸ 출발(`osteotomy-cooling-delivery-route-risk-quantification-overview`) 세줄: 선행 overview의 "차가운 관주가 1순위"를 넘어 **냉각을 어떻게 전달하는가, 냉각이 있을 때 무엇이 남는가**를 그 이후 추가된 6편으로 정리한다. 관주 부재의 효과가 압도적(열화상 확장 골삭제 120편, ≥47°C OR 177.5; Paeßens 2025)이고, 관주 *경로*가 새 변수(가이드 내부 채널 3.50 vs 외부 9.48 vs 무관주 31.41°C, 고형 레진; Shobair 2026)이며, 펠티어 건식 냉각이 소 늑골에서 식염수보다 낮은 ΔT(2.00 vs 5.45°C)와 

- `osteotomy-cooling-delivery-route-risk-quantification-overview` [overviews] (HIGH-no-target, '상반된' · 상반)
  - **근거 문장**: > - **측정법이 결론을 바꾼다**: 무관주 OD(골밀도화) D3 시험(Kömü 2026, 적외선 열화상, 단계별 Tmax)은 최고 45.45°C로 47°C 미만인 반면, 계면 열화상(Paeßens)은 무관주 시편이 대부분 47°C 초과·최고 116.4°C. 측정 위치·시점이 다르므로 같은 "무관주 안전성" 질문에 상반된 답이 나온다 — Kömü는 초록만 보유(full text 없음).
  - ▸ 출발(`osteotomy-cooling-delivery-route-risk-quantification-overview`) 세줄: 선행 overview의 "차가운 관주가 1순위"를 넘어 **냉각을 어떻게 전달하는가, 냉각이 있을 때 무엇이 남는가**를 그 이후 추가된 6편으로 정리한다. 관주 부재의 효과가 압도적(열화상 확장 골삭제 120편, ≥47°C OR 177.5; Paeßens 2025)이고, 관주 *경로*가 새 변수(가이드 내부 채널 3.50 vs 외부 9.48 vs 무관주 31.41°C, 고형 레진; Shobair 2026)이며, 펠티어 건식 냉각이 소 늑골에서 식염수보다 낮은 ΔT(2.00 vs 5.45°C)와 

- `osteotomy-cooling-delivery-route-risk-quantification-overview` [overviews] (SOFT→tur-2026-guided-conventional-pilot-drill-thermal-evaluation, 'whereas' · 반면(대조))
  - **근거 문장**: **The guided-surgery penalty is not a constant.** Tur 2026 ([[implants/osteotomy-thermal/tur-2026-guided-conventional-pilot-drill-thermal-evaluation]], robotic drilling, 160 preparations, 800 rpm, 50 mL/min, BoneSim bone substitute) splits the pilot phase by guide design. Under external irrigation the 2.0 mm **sleeve** guide was *cooler* than conventional drilling (10 mm: 9.44 vs 13.40°C, p=0.0107
  - ▸ 출발(`osteotomy-cooling-delivery-route-risk-quantification-overview`) 세줄: 선행 overview의 "차가운 관주가 1순위"를 넘어 **냉각을 어떻게 전달하는가, 냉각이 있을 때 무엇이 남는가**를 그 이후 추가된 6편으로 정리한다. 관주 부재의 효과가 압도적(열화상 확장 골삭제 120편, ≥47°C OR 177.5; Paeßens 2025)이고, 관주 *경로*가 새 변수(가이드 내부 채널 3.50 vs 외부 9.48 vs 무관주 31.41°C, 고형 레진; Shobair 2026)이며, 펠티어 건식 냉각이 소 늑골에서 식염수보다 낮은 ΔT(2.00 vs 5.45°C)와 
  - ▸ 대상(`tur-2026-guided-conventional-pilot-drill-thermal-evaluation`) 세줄: 소 뼈 표준화 모델 로봇 드릴링 160회: 2.0 mm 슬리브 유도 수술(GS)은 외부 냉각 시 일반 드릴링(CD)보다 유의미하게 낮은 온도(p=0.0107/0.0005), 반면 2.8 mm 부분 유도 수술은 외부 냉각 시 CD보다 높은 온도(10 mm 깊이 p=0.0256). 외부 냉각을 적용한 모든 그룹은 골괴사 임계온도(44–47 °C)를 넘지 않았다. 결론: 파일럿 드릴 단계에서 냉각 효율은 드릴 직경만이 아니라 가이드 설계(슬리브 유형·관개 접근성)와 상호작용하며, 직경이 클수록 충분한 

- `osteotomy-cooling-delivery-route-risk-quantification-overview` [overviews] (AMBIG→tur-2025-scais-cip-guided-conventional-drill-diameter-heat, 'whereas' · 반면(대조))
  - **근거 문장**: **The guided-surgery penalty is not a constant.** Tur 2026 ([[implants/osteotomy-thermal/tur-2026-guided-conventional-pilot-drill-thermal-evaluation]], robotic drilling, 160 preparations, 800 rpm, 50 mL/min, BoneSim bone substitute) splits the pilot phase by guide design. Under external irrigation the 2.0 mm **sleeve** guide was *cooler* than conventional drilling (10 mm: 9.44 vs 13.40°C, p=0.0107
  - ▸ 출발(`osteotomy-cooling-delivery-route-risk-quantification-overview`) 세줄: 선행 overview의 "차가운 관주가 1순위"를 넘어 **냉각을 어떻게 전달하는가, 냉각이 있을 때 무엇이 남는가**를 그 이후 추가된 6편으로 정리한다. 관주 부재의 효과가 압도적(열화상 확장 골삭제 120편, ≥47°C OR 177.5; Paeßens 2025)이고, 관주 *경로*가 새 변수(가이드 내부 채널 3.50 vs 외부 9.48 vs 무관주 31.41°C, 고형 레진; Shobair 2026)이며, 펠티어 건식 냉각이 소 늑골에서 식염수보다 낮은 ΔT(2.00 vs 5.45°C)와 

- `clear-aligner-indications-limitations` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: > - **상악확장**: 성장기서 CAT 확장은 가능하나 conventional expander 대비 유의 적음(Fonseca-Planells 2026), 확장은 주로 **치조성(dentoalveolar)**, 골격엔 conventional 우위. 성인 예측성 후향코호트(de la Rosa-Gay 2025, 98명·multilevel GLMM) — Invisalign 확장 **오차 0.92 mm·과소확장 72.2%**, 상악·구치·crossbite·대량 계획확장일수록 악화. 성인 SR+MA 최초(xianggang 2026, 6편·233명, GRADE 포함) — 부위별 예측성: **1소구치 80.73%(GRADE high·최고)** > 2소구치 78.74%(GRADE moderate) > 1대구치 71.57%
  - ▸ 출발(`clear-aligner-indications-limitations`) 세줄: 투명교정(Clear Aligner Therapy, CAT) 위키 78편을 효율(착용 프로토콜·개방교합 기전·제품라인별 예측성 포함)·이동특이 한계(발치 Roller Coaster Effect·스피 곡선 성형 실패·전치 3D 정확도·구치 근원심 SR·발치 공간폐쇄 SR+MA 포함)·Class II 전략·Class III camouflage/성장기 증례(수술 후 CAT SR 포함)·생체역학/설계(attachment 재료과학·실측 force/moment·브랜드 VTS 비교 포함)·확장(혼합치열 2년 안

- `ceramic-bonding-hf-silane-contamination-overview` [overviews] (SOFT→kamis-2023-cold-plasma-zirconia-resin-cement-bond, 'whereas' · 반면(대조))
  - **근거 문장**: - [[dental-materials/zirconia/kamis-2023-cold-plasma-zirconia-resin-cement-bond]] [in-vitro, abstract-only] — in-vitro study: cold plasma alone did not improve resin bond to zirconia, whereas plasma plus a 10-MDP primer did. The primer remains the active step.
  - ▸ 출발(`ceramic-bonding-hf-silane-contamination-overview`) 세줄: 9편 인 비트로(in vitro) 연구 종합: 실리카 기반 세라믹 접착 성공은 4가지 결정의 연쇄 — ①불산(HF) 농도 ≥3%(장석계, 노화 후 안정; Venturini 2015 — 10%가 5%보다 결합강도 높음; Moura 2020), ②별도 사전가수분해 실란 프라이머(대부분 유니버설 접착제는 비활성 실록산 함유, Calibra Silane만 활성 실라놀; Dimitriadi 2019 NMR), ③실란 후 접착제 레이어(실란 단독보다 더 높음; 단독 실란 3종 중 1종은 무처리와 차이 없음;
  - ▸ 대상(`kamis-2023-cold-plasma-zirconia-resin-cement-bond`) 세줄: 냉각 대기압 플라즈마 (Cold Atmospheric Pressure Plasma, CAPP) 단독은 지르코니아-레진시멘트 전단결합강도 (Shear Bond Strength, SBS)를 유의하게 향상시키지 않으나, CAPP + 10-메타크릴로일옥시데실 디하이드로겐 포스페이트 (10-Methacryloyloxydecyl Dihydrogen Phosphate, 10-MDP) 프라이머 조합(PPR)은 대조군 대비 유의하게 높은 SBS를 나타냈다. 샌드블라스팅+프라이머(SPR)와 레이저+플라즈마+프라이머

- `mandibular-third-molar-management-overview` [overviews] (HIGH-far→ghaeminia-2020-surgical-removal-retention-asymptomatic-impacted-wisdom, 'refut' · 반증)
  - **근거 문장**: **Why the prophylactic tier has to be a judgment call (Ghaeminia 2020).** The Cochrane review [[oral-surgery/third-molar/ghaeminia-2020-surgical-removal-retention-asymptomatic-impacted-wisdom]] (4th update; searches to 2019) shows how thin the comparative base is: only two studies have ever compared removal with retention of asymptomatic, disease-free impacted third molars — one RCT (77 adolescent
  - ▸ 출발(`mandibular-third-molar-management-overview`) 세줄: 하악 사랑니 관리 10편 종합: 매복은 측정 가능한 병리 부담(치관주위염 82.4%, M2M 원심 우식 18.8%, 치주병변 14.8%; Ye 2021, n=432)을 만들고 매복 형태가 병리 종류를 예측하며, 전문가 합의(Sun 2026)가 3단계 적응증(확정적 병리·치료적·예방적)을 제시하나 무증상 예방발치의 비교근거는 2편·매우 낮은 확실성뿐이며(Ghaeminia 2020 Cochrane), 치관주위염은 국소 세척·NSAIDs 우선·항생제는 확산·전신 증상 시에만(Schmidt 2021, 실

- `implant-failure-mbl-surgical-prosthetic-choices-overview` [overviews] (SOFT→arbildo-vega-2025-short-vs-standard-implants-edentulous-umbrella-review, 'disagree' · 불일치)
  - **근거 문장**: **But Lin's survival deficit is contested by a larger synthesis, and the disagreement is informative rather than embarrassing.** [[implants/short-narrow/arbildo-vega-2025-short-vs-standard-implants-edentulous-umbrella-review]] (umbrella of **60 systematic reviews**, 790 records screened, PROSPERO CRD42020218497) finds **survival, failure, and prosthetic complications all non-significant** between 
  - ▸ 출발(`implant-failure-mbl-surgical-prosthetic-choices-overview`) 세줄: 이 하위 종합은 모체 후기 실패·변연골 소실 종합의 외과·보철 선택 단락을 담는다: 경사 식립, 플랩리스 수술, 단축 임플란트, 부하 시점, 관골 임플란트. 경사 임플란트의 변연골 불이익은 후기에 나타나는 비용이고, 플랩리스의 실패 신호는 편향 산물이며, 단축 임플란트 결과는 길이 정의와 추적 기간에 따라 달라지고, 즉시 부하는 안정성 범위 안에서만 동등하다. 관골 임플란트는 방사선 치료를 받은 암 환자에서도 높은 생존을 보이며, 방사선 신호는 null이 아니라 검정력이 부족한 near-miss다
  - ▸ 대상(`arbildo-vega-2025-short-vs-standard-implants-edentulous-umbrella-review`) 세줄: Umbrella review (SR 60편, 790건 검색; PROSPERO CRD42020218497) — short vs standard 임플란트의 생존율·실패·보철 합병증·MBL·생물학적 합병증 비교. 생존율·임플란트 실패·보철 합병증은 유의차 없음; short 임플란트에서 MBL 적음, 생물학적 합병증 적음(고신뢰도 등급). Short 임플란트는 수직 골량 부족 환자에서 덜 침습적·실행 가능한 대안 — 이 umbrella review는 동등성+MBL 이점 명제의 최고 근거수준 지지.

- `masticatory-muscle-functional-activation-overview` [overviews] (HIGH-no-target, '반론' · 반론)
  - **근거 문장**: > - **모델의 반론은 가설일 뿐**: 범용 근골격 모델에서 상두가 부분 개구 근력 비중 50.28%로 최대 (Kim 2026) — 그러나 상세 결과 1명, 사후 품질기준, 스케일링 없는 남성 CT 모델, 저자 스스로 "검증 안 된 모델 생성 가설". 또 다른 모델은 외측익돌근을 빼도 개구 약 36.8 mm 추정 (Tüz 2022, 초록만). **모델 둘 다 근전도 교과서를 뒤집을 무게가 없다.**
  - ▸ 출발(`masticatory-muscle-functional-activation-overview`) 세줄: 2026-12-18 서베일런스 3편(저작 중 표면 근전도 Sasa 2022, 발화 중 익돌근 근내 근전도 Murray 2022, 운동학 기반 근골격 모델 Kim 2026)과 기존 운동학·사체·영상·근전도 17편, 총 20편으로 개구·폐구·교합 단계마다 어느 저작근이 일하는지, 교과서 순서 중 어디까지가 실제 측정인지를 종합한다. 측정으로 확인된 것은 네 가지뿐이다 — 개구는 처음부터 회전 + 활주(회전 10°당 과두 5.51 mm, 순수 경첩 단계 없음), 외측익돌근 하두는 개구 시작·내측익돌근은

- `masticatory-muscle-functional-activation-overview` [overviews] (HIGH-no-target, 'Contradict' · 반박·충돌)
  - **근거 문장**: ## Contradictions and tensions
  - ▸ 출발(`masticatory-muscle-functional-activation-overview`) 세줄: 2026-12-18 서베일런스 3편(저작 중 표면 근전도 Sasa 2022, 발화 중 익돌근 근내 근전도 Murray 2022, 운동학 기반 근골격 모델 Kim 2026)과 기존 운동학·사체·영상·근전도 17편, 총 20편으로 개구·폐구·교합 단계마다 어느 저작근이 일하는지, 교과서 순서 중 어디까지가 실제 측정인지를 종합한다. 측정으로 확인된 것은 네 가지뿐이다 — 개구는 처음부터 회전 + 활주(회전 10°당 과두 5.51 mm, 순수 경첩 단계 없음), 외측익돌근 하두는 개구 시작·내측익돌근은

- `digital-workflow-decision-ladder` [overviews] (HIGH-no-target, '뒤집' · 뒤집음)
  - **근거 문장**: > - 축1 보강(2026-09): 고정성 교정장치(브라켓±와이어) 존재 시엔 자연치 원칙이 뒤집혀 IOS가 알지네이트보다 우수(28–141 vs 103–212µm, Schlenz 2022); 클리어얼라이너 부착물 모형에서도 Primescan·TRIOS 3가 최상위 재확인, 오차 목표 ~50µm(Oğuz 2026); 정확도가 혼재된 상황에서도 chairside time·환자 편의는 측정된 연구 전부에서 IOS 우위이나 근거는 10편 중 2편 한정(Ramos-Morro 2026). [확인]
  - ▸ 출발(`digital-workflow-decision-ladder`) 세줄: 35편 4축+교합 축 결정 사다리(IOS 정확도 4 SR/우산형+2 in-vitro, CAIS SR+NMA, AI 진단 다수 SR/후향, LLM SR+MA+우산형): IOS는 단관·소악궁 임상 표준(trueness 50–100µm)이나 전악·무치악 오차 누적(50–200µm), 무치악은 기공실 스캐너·전통 인상 우선. CAIS: 즉시식립·심미·다중 임플란트에서 dynamic/full-static이 freehand 우위(Schiavon 2025 SR+NMA, 7 RCT, 338 임플란트); AI 진

- `unopposed-tooth-overeruption-overview` [overviews] (HIGH-no-target, '반박' · 반박)
  - **근거 문장**: > - 흔한 오판: "엔도한 치아라 더/덜 정출한다"(근거 없음·기전상 무관), "크라운 씌우면 정출 안 한다"(전체 치아가 이동), "대합치 없으면 무조건 빨리 보철"(저위험치는 과한 개입), "정출은 수직만"(경사·회전 동반), "인접 치아가 공간 채우면 정출 해결"(Smith 1996 반박).
  - ▸ 출발(`unopposed-tooth-overeruption-overview`) 세줄: 17편 종합: 대합치 없는 후방 치아의 ~83%가 정출(단기 ~9개월 평균 0.43 mm / 최대 0.75 mm; CBCT 5년 기준 근심교두 1.37 mm [Hong 2023]; ~72%는 1 mm 미만; 초기 최대 속도; 수직+협측경사+회전 3D); ~18%는 전혀 안 움직임; 정출은 PDL·치조골 매개라 치수 생활력 무관. 고정 retention도 부분접촉 대비 효과 없어(Livas 2016); 5년 후 인접 하악 제2대구치 근심 경사 (Mesial Tipping) 57.47°·협측 CEJ 

- `unopposed-tooth-overeruption-overview` [overviews] (HIGH-no-target, '뒤집' · 뒤집음)
  - **근거 문장**: > - **연령 효과의 경계 (중요 — 이번 개정에서 조정)**: "젊을수록 많이 정출"의 강한 근거는 **랫드 실험**(Fujita 2009, Denes 2020)이다. 사람 데이터로 연령을 조절인자로 검정한 유일한 풀링 분석인 Fan 2026 메타회귀에서는 **연령이 유의하지 않았다**. 뒤집혔다기보다 **측정 대상이 다르다** — 랫드는 어린 개체 vs 성체의 정출 *속도·크기*, Fan은 성인 코호트 안에서의 교합 *재확립 성공 여부*. 임상 함의: 성인 환자에서 "나이가 어리니 훨씬 빠를 것"이라는 추정은 동물 근거에 기대고 있으며 성인 연령대 안에서는 검증되지 않았다.
  - ▸ 출발(`unopposed-tooth-overeruption-overview`) 세줄: 17편 종합: 대합치 없는 후방 치아의 ~83%가 정출(단기 ~9개월 평균 0.43 mm / 최대 0.75 mm; CBCT 5년 기준 근심교두 1.37 mm [Hong 2023]; ~72%는 1 mm 미만; 초기 최대 속도; 수직+협측경사+회전 3D); ~18%는 전혀 안 움직임; 정출은 PDL·치조골 매개라 치수 생활력 무관. 고정 retention도 부분접촉 대비 효과 없어(Livas 2016); 5년 후 인접 하악 제2대구치 근심 경사 (Mesial Tipping) 57.47°·협측 CEJ 

- `edentulous-maxilla-implants-gccg-consensus-overview` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: - **Overdenture**: at least four implants (G1 Rec5, 81%) — maxillary overdentures on fewer than four had significantly higher implant loss (Kern 2016 as cited); the only contradicting citation is a satisfaction study on two-implant overdentures. Four vs six bar-retained implants gave comparable PROMs in the transition SR (Lin 2026).
  - ▸ 출발(`edentulous-maxilla-implants-gccg-consensus-overview`) 세줄: 1차 GCCG 상악 무치악 특집호 중 위키 보유 21편(총괄 지침, 그룹 보고서 4, COS 델파이, 설문 5, 결과측정 SR 8, 방법론 논평, 보철 SR+MA)을 종합. 설문으로 초안을 만들고 근거로 나중에 라벨링한 구조 — 근거 일치 라벨은 Group 1이 12개 중 6개, Group 2가 6개 중 5개, Group 4가 14개 중 12개였고, 의뢰된 SR 8편은 모두 치료 비교가 아닌 결과측정 지도화(4 vs 6 RCT 1편, 식립 시기 비교 연구 0편). 임상 수렴점: 만족하는 의치 착용

- `periosteal-elevation-alveolar-blood-supply-overview` [overviews] (SOFT→weng-2000-contribution-of-the-periosteum-to-bone, 'disagree' · 불일치)
  - **근거 문장**: - **Periosteum as a barrier — two animal models disagree** (added 2026-12-16): in 5 cynomolgus monkeys with mesh-maintained mandibular-angle defects, adding an ePTFE membrane over the periosteum-lined flap increased new bone (77.2±7.5% vs 68.6±8.4%, P=0.018), with similar mineralization ([[bone-regeneration/weng-2000-contribution-of-the-periosteum-to-bone]]); in 12 rabbits with 5 mm frontal-bone d
  - ▸ 출발(`periosteal-elevation-alveolar-blood-supply-overview`) 세줄: 26편(동물 형태계측 5·기법·해부 7·플랩리스 전환 7·판막 두께·사람 관류 5·골막 차단 기능 동물 2)을 혈행 축으로 종합: 점막골막판 (Mucoperiosteal Flap) 거상은 직접 측정 가능한 관류 손상(최소 3일, 치간부 7일 지속)과 치조골 관통 순환로의 단절을 유발하고, 3–28일에 걸친 강력한 혈관신생 (Angiogenesis)-골 리모델링 연쇄(3일 싹돋움·내감식 → 7–14일 정맥상 혈관+파골/조골 병행 → 21–28일 망상 재구성)로 회복된다. 사람 분할구강 레이저 도플러
  - ▸ 대상(`weng-2000-contribution-of-the-periosteum-to-bone`) 세줄: 5마리 원숭이 하악각 양측 결손에서 티타늄 메시로 5 mm 공간을 유지한 뒤 골막이 있는 판 위에 ePTFE막을 추가한 군과 추가하지 않은 군을 비교했다. 4개월 후 신생골은 77.2±7.5% 대 68.6±8.4%로 막 추가군이 유의하게 높았고(P=0.018), 신생골 내 광화도는 차이가 없었다(80.0±3.6% 대 82.5±5.0%). 공간유지가 확보된 조건에서도 골막 아래 ePTFE 차폐가 골형성을 촉진했다.

- `periosteal-elevation-alveolar-blood-supply-overview` [overviews] (AMBIG→hasuike-2019-pedicle-periosteum-as-a-barrier, 'disagree' · 불일치)
  - **근거 문장**: - **Periosteum as a barrier — two animal models disagree** (added 2026-12-16): in 5 cynomolgus monkeys with mesh-maintained mandibular-angle defects, adding an ePTFE membrane over the periosteum-lined flap increased new bone (77.2±7.5% vs 68.6±8.4%, P=0.018), with similar mineralization ([[bone-regeneration/weng-2000-contribution-of-the-periosteum-to-bone]]); in 12 rabbits with 5 mm frontal-bone d
  - ▸ 출발(`periosteal-elevation-alveolar-blood-supply-overview`) 세줄: 26편(동물 형태계측 5·기법·해부 7·플랩리스 전환 7·판막 두께·사람 관류 5·골막 차단 기능 동물 2)을 혈행 축으로 종합: 점막골막판 (Mucoperiosteal Flap) 거상은 직접 측정 가능한 관류 손상(최소 3일, 치간부 7일 지속)과 치조골 관통 순환로의 단절을 유발하고, 3–28일에 걸친 강력한 혈관신생 (Angiogenesis)-골 리모델링 연쇄(3일 싹돋움·내감식 → 7–14일 정맥상 혈관+파골/조골 병행 → 21–28일 망상 재구성)로 회복된다. 사람 분할구강 레이저 도플러

- `oral-lichen-planus-overview` [overviews] (SOFT→kaur-2022-oral-lichen-planus-malignant-disorder-appraisal, 'challenges the' · 도전)
  - **근거 문장**: OLP is classified as an oral potentially malignant disorder (OPMD), and Warnakulasuriya 2025 cites a transformation rate of **1.14%–2.28%**. But the **synthesis of transformation risk deliberately lives in the `oral-medicine/opmd` subcategory, not here** — this page's job is diagnosis, treatment, and systemic association. For context only: the opmd pages give a pooled **2.28% (95% CI 1.49–3.20)** 
  - ▸ 출발(`oral-lichen-planus-overview`) 세줄: 구강편평태선 (Oral Lichen Planus, OLP) 5편을 진단·치료·전신연관 3축으로 종합하되, 악성전환 위험은 `oral-medicine/opmd` 하위카테고리로 분리하고 여기서는 교차참조만 한다. 최고 치료 근거 (Lodi 2020 코크란 SR+MA, 35 RCT/1474명) 는 국소 스테로이드가 위약 대비 통증 해소 RR 1.91 (95% CI 1.08–3.36, 낮은 근거) · 임상적 해소 불확실 (RR 6.00, 매우 낮은 근거) · 타크롤리무스가 클로베타솔보다 나을 수 있음 (
  - ▸ 대상(`kaur-2022-oral-lichen-planus-malignant-disorder-appraisal`) 세줄: 구강편평태선 (Oral Lichen Planus, OLP)을 구강잠재악성질환 (Oral Potentially Malignant Disorder, OPMD)으로 계속 분류해야 하는지 묻는 편집자 서한(J Oral Maxillofac Pathol 2022)으로, 새 자료나 통합분석은 없다. 최근 보고된 악성전환율로 0.44–2.28%를 인용하고, 불충분한 진단기준·생검 없는 진단·부정확한 추적이 전환율을 부풀렸다고 주장한다. 저자들은 OPMD 분류를 재고하자고 제안하며, 암 위험 설명이 암 공포를 일

- `oral-lichen-planus-overview` [overviews] (AMBIG→chiang-2021-lichen-planus-malignant-transformation-review, 'challenges the' · 도전)
  - **근거 문장**: OLP is classified as an oral potentially malignant disorder (OPMD), and Warnakulasuriya 2025 cites a transformation rate of **1.14%–2.28%**. But the **synthesis of transformation risk deliberately lives in the `oral-medicine/opmd` subcategory, not here** — this page's job is diagnosis, treatment, and systemic association. For context only: the opmd pages give a pooled **2.28% (95% CI 1.49–3.20)** 
  - ▸ 출발(`oral-lichen-planus-overview`) 세줄: 구강편평태선 (Oral Lichen Planus, OLP) 5편을 진단·치료·전신연관 3축으로 종합하되, 악성전환 위험은 `oral-medicine/opmd` 하위카테고리로 분리하고 여기서는 교차참조만 한다. 최고 치료 근거 (Lodi 2020 코크란 SR+MA, 35 RCT/1474명) 는 국소 스테로이드가 위약 대비 통증 해소 RR 1.91 (95% CI 1.08–3.36, 낮은 근거) · 임상적 해소 불확실 (RR 6.00, 매우 낮은 근거) · 타크롤리무스가 클로베타솔보다 나을 수 있음 (

- `oral-lichen-planus-overview` [overviews] (AMBIG→gonzalez-moles-2021-lichen-planus-malignant-transformation-sr, 'challenges the' · 도전)
  - **근거 문장**: OLP is classified as an oral potentially malignant disorder (OPMD), and Warnakulasuriya 2025 cites a transformation rate of **1.14%–2.28%**. But the **synthesis of transformation risk deliberately lives in the `oral-medicine/opmd` subcategory, not here** — this page's job is diagnosis, treatment, and systemic association. For context only: the opmd pages give a pooled **2.28% (95% CI 1.49–3.20)** 
  - ▸ 출발(`oral-lichen-planus-overview`) 세줄: 구강편평태선 (Oral Lichen Planus, OLP) 5편을 진단·치료·전신연관 3축으로 종합하되, 악성전환 위험은 `oral-medicine/opmd` 하위카테고리로 분리하고 여기서는 교차참조만 한다. 최고 치료 근거 (Lodi 2020 코크란 SR+MA, 35 RCT/1474명) 는 국소 스테로이드가 위약 대비 통증 해소 RR 1.91 (95% CI 1.08–3.36, 낮은 근거) · 임상적 해소 불확실 (RR 6.00, 매우 낮은 근거) · 타크롤리무스가 클로베타솔보다 나을 수 있음 (

- `peri-implantitis-risk-assessment-overview` [overviews] (SOFT→monje-2025-long-term-surgical-treatment-outcomes, 'whereas' · 반면(대조))
  - **근거 문장**: - **Do not confuse with residual peri-implant pockets after treatment.** Monje 2025 ([[implants/peri-implantitis/monje-2025-long-term-surgical-treatment-outcomes]]) found that residual *peri-implant* pockets ≥6 mm after surgery carry about 8× higher recurrence odds — a post-treatment signal on the implant, whereas Ferrarotti's exposure is residual *periodontal* pockets on teeth before placement. B
  - ▸ 출발(`peri-implantitis-risk-assessment-overview`) 세줄: 임플란트주위염 위험도 *평가·예측*에 초점을 둔 종합(치료가 아닌 예측) — 위험인자 엄브렐라 2편(Giok 2024, Tarce 2025=PiRA Part 1), 후향 예측모델 구축(Quirynen 2025=PiRA Part 2), 전자담배 엄브렐라(Fathi 2024), 점막염 보조요법 엄브렐라(Chuachamsai 2022), 잔존 치주낭 체계적 문헌고찰(Ferrarotti 2026), 지르코니아 임플란트 유병률 메타분석(Moraschini 2026). 엄브렐라 전반에서 치주염 과거력(OR 
  - ▸ 대상(`monje-2025-long-term-surgical-treatment-outcomes`) 세줄: 임플란트주위염(Peri-implantitis) 외과적 치료의 장기(≥5년) 결과를 검토한 체계적 문헌고찰(Systematic Review, 정성적 종합·메타분석 불가) — 17개 연구(23개 치료군, 환자 839명, 임플란트 1326개, 평균 추적 75.4개월), 임플란트 주위 지지치료(Supportive Peri-implant Care, 약 3회/년) 하에서 분석. 평균 질환 해소율(disease resolution)은 58.6%(범위 30.4–97.7%), 진행성 골소실 억제율 69.6%, 출

- `single-vs-multivisit-endodontic-outcomes-overview` [overviews] (HIGH-no-target, '상반된' · 상반)
  - **근거 문장**: > - nuance 2 — 상반된 치유 우위: Rossi-Fedele 2023 SR+MA가 단일내원 소폭 치유 우위(RR 1.10) 보고. 다만 무증상 치아 3편뿐이고 한 편이 가중치 77.2%를 차지하며 그 편을 빼면 비유의 → 우위로 단정하지 않는다.
  - ▸ 출발(`single-vs-multivisit-endodontic-outcomes-overview`) 세줄: 8편 종합 (Cochrane SR+MA 47 RCT, SR+MA+TSA 29 RCT, RCT 3편 — 1차성 근단치주염·술후 통증·재치료) — 단일내원 vs 다회내원 근관치료 결과 비교. 모든 8편이 수렴: 방사선학적 치유(Mergoni 2022 RR 0.93, 중등도 확실성), 장기 합병증(Schwendicke 2017 RR 1.00), 술후 통증에서 임상적으로 유의한 차이 없음 — 1차성 근단치주염(Bobba 2026 93.3% vs 86.7%, p>0.05)·재치료(Karaoğlan 2022

- `dentin-pulp-complex-dentinogenesis-aging-overview` [overviews] (HIGH-far→nassri-2025-full-pulpotomy-human-histology-three-calcium-silicate-cements-rct, 'contradict' · 반박·충돌)
  - **근거 문장**: | Cross-ref: human bridge histology | [[endodontics/vpt/nassri-2025-full-pulpotomy-human-histology-three-calcium-silicate-cements-rct]] | rct (human histology, 60 premolars, 15–20 y) | Full pulpotomy in SIP, MTA/Biodentine/TotalFill: no material difference; at 6 months bridge initial 20/30, incomplete 10/30, complete 0/30 | Figure caption contradicts Table 1; H&E only, no tubularity; n=10 per cell
  - ▸ 출발(`dentin-pulp-complex-dentinogenesis-aging-overview`) 세줄: 14편 종합(핵심 8편: 서술 리뷰 6·사람 조직형태계측 1·ex vivo micro-CT 1, 교차참조 6편): 상아모세포 (Odontoblast)는 치아 일생 동안 살아남아 2차 상아질 (Secondary Dentin)을 평생 쌓고, 침입하는 우식 세균을 감지하며, 손상에는 두 경로의 3차 상아질 (Tertiary Dentin)로 반응한다 — 생존 상아모세포의 반응성 상아질 (Reactionary Dentin)과 전구세포 유래 상아모세포양 세포의 수복성 상아질 (Reparative Dentin

- `dentin-pulp-complex-dentinogenesis-aging-overview` [overviews] (HIGH-no-target, 'Contradict' · 반박·충돌)
  - **근거 문장**: | Secondary | Same odontoblasts | From occlusal contact / root completion, lifelong | Tubular; sharper S-curve of tubules (Goldberg) | ~0.4 µm/day (Farges) vs 10 µm then ~4 µm/day (Goldberg) — see Contradictions |
  - ▸ 출발(`dentin-pulp-complex-dentinogenesis-aging-overview`) 세줄: 14편 종합(핵심 8편: 서술 리뷰 6·사람 조직형태계측 1·ex vivo micro-CT 1, 교차참조 6편): 상아모세포 (Odontoblast)는 치아 일생 동안 살아남아 2차 상아질 (Secondary Dentin)을 평생 쌓고, 침입하는 우식 세균을 감지하며, 손상에는 두 경로의 3차 상아질 (Tertiary Dentin)로 반응한다 — 생존 상아모세포의 반응성 상아질 (Reactionary Dentin)과 전구세포 유래 상아모세포양 세포의 수복성 상아질 (Reparative Dentin

- `dentin-pulp-complex-dentinogenesis-aging-overview` [overviews] (HIGH-no-target, 'Contradict' · 반박·충돌)
  - **근거 문장**: ## Contradictions and Qualifications
  - ▸ 출발(`dentin-pulp-complex-dentinogenesis-aging-overview`) 세줄: 14편 종합(핵심 8편: 서술 리뷰 6·사람 조직형태계측 1·ex vivo micro-CT 1, 교차참조 6편): 상아모세포 (Odontoblast)는 치아 일생 동안 살아남아 2차 상아질 (Secondary Dentin)을 평생 쌓고, 침입하는 우식 세균을 감지하며, 손상에는 두 경로의 3차 상아질 (Tertiary Dentin)로 반응한다 — 생존 상아모세포의 반응성 상아질 (Reactionary Dentin)과 전구세포 유래 상아모세포양 세포의 수복성 상아질 (Reparative Dentin

- `btx-orofacial-applications-overview` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: - 축 2 TMD = [상충] for placebo 비교, [확인] for standard 비교 (대등), [중등도] OS vs BTX-A (Aldosari SR+MA)
  - ▸ 출발(`btx-orofacial-applications-overview`) 세줄: 보툴리눔독소 A (Botulinum Toxin Type A, BoNT-A) 구강안면 6축 27편 통합: 거미스마일(Gummy Smile) pooled −3.22mm(2주)·−2.70mm(3개월), 6개월 감쇠(Rojo-Sanchis 2023 SR+MA); 근원성 턱관절장애(TMD)·근막통증은 위약 대비 근거가 엇갈리고 스플린트·표준치료와 동등(Aldosari 2026 SR+MA; NS) — BoNT-A는 TMD 2차 치료. 반복 교근 주사 trade-off: 교근 위축·측두근 보상성 비대·골밀도 

- `osteotomy-drilling-heat-determinants-irrigation-overview` [overviews] (HIGH-no-target, '반박' · 반박)
  - **근거 문장**: > - **상황 증폭인자 — 가이드수술(guided surgery)**: 금속 슬리브가 외부 관주를 차단해 **피질골 입구부에서만** 발열↑(Markovic: 입구 p<0.001, 중간·바닥 NS; 가이드온도↔골온도 rho=0.868). SR에서도 대부분의 연구가 가이드에서 발열이 컸지만 일부 비교는 비유의였고, 1500·2000 rpm에서 역치 돌파 사례가 있다(Saxena) → 금속 슬리브 full-guided라면 저자 제안은 냉각 saline + 400–800 rpm. **[2026-10-02 추가] Gökçe-Uçkun 2025 엑스비보 양 장골능(D3, n=40, 192 와위)이 이를 정량 확인**: 10°C 냉세척이 24°C 세척·저속무세척보다 유의하게 저온(p=0.001); 저속무세척(300–6
  - ▸ 출발(`osteotomy-drilling-heat-determinants-irrigation-overview`) 세줄: 임플란트 골절제 드릴링 발열 36편을 "요인 나열"이 아니라 **무엇을 실제로 통제할지의 근거가중 순위**로 재구성: 47°C/1분 괴사 역치(Timon 2019 교차검증; 정형외과 ~50°C), 다인자 프레이밍(Chauhan 2018 SR 34편; Jung 2021 내부·외부 인자 분류), 생물학적 endpoint(Heuzeroth 2021 in vivo 미니피그 n=36; Kosior 2025 조직학적 골상 점수). 여러 결정인자를 맞대결시킨 연구에서 **관주 온도가 가장 재현성 높은 지렛대*

- `osteotomy-drilling-heat-determinants-irrigation-overview` [overviews] (HIGH-far→saxena-2024-guided-implant-drilling-bone-temperature, 'overturn' · 결론 뒤집음)
  - **근거 문장**: **Tier 3 — situational amplifiers.** Guided surgery: Markovic localizes the guide penalty to the *cortical entrance only* (entrance p<0.001; middle/bottom NS), driven by sleeve obstruction of irrigation plus conductive heating from the metal sleeve itself (guide-temp ↔ bone-temp Spearman rho=0.868); Saxena's SR ([[implants/osteotomy-thermal/saxena-2024-guided-implant-drilling-bone-temperature]]) f
  - ▸ 출발(`osteotomy-drilling-heat-determinants-irrigation-overview`) 세줄: 임플란트 골절제 드릴링 발열 36편을 "요인 나열"이 아니라 **무엇을 실제로 통제할지의 근거가중 순위**로 재구성: 47°C/1분 괴사 역치(Timon 2019 교차검증; 정형외과 ~50°C), 다인자 프레이밍(Chauhan 2018 SR 34편; Jung 2021 내부·외부 인자 분류), 생물학적 endpoint(Heuzeroth 2021 in vivo 미니피그 n=36; Kosior 2025 조직학적 골상 점수). 여러 결정인자를 맞대결시킨 연구에서 **관주 온도가 가장 재현성 높은 지렛대*

- `implants-soft-tissue-km-augmentation-techniques` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: > - **상충·주의**: "VCMX = CTG"(Rios-Osorio 2025 pairwise MA, MD 0.02 mm)는 식립 시점 네트워크와 맞지 않는다. **식립 시점 안에서도 근거가 갈린다**(2026-12-09 정정): 3군 RCT Papantonatou 2026(25명·32개, 상악 전치부, 6개월)은 오히려 VCMX가 CTG보다 두께 증가가 컸다(+1.64 vs +0.93 mm; 6개월 2.55 vs 2.06 mm, 전문 p=0.026, 초록은 수치상 차이로 기술) — 저자들은 CTG가 더 두꺼워진 Cosyn 2022(위키 미보유)와 다르다고 적었다. 이전 판은 이 RCT를 "CTG > VCMX"로 적어 "시점 차이" 설명의 근거로 썼으나 방향이 반대였다; 시점 설명은 이제 Avila 네트워
  - ▸ 출발(`implants-soft-tissue-km-augmentation-techniques`) 세줄: 임플란트주위 각화점막(KM) 증대 술식 선택은 목표(폭 vs. 두께/심미), 타이밍(식립 시·2차 수술·유지관리), 부위(하악 구치 vs. 전치부 심미), 공여부 이환율 수용 여부에 따라 분기된다. APF/전정성형술+FGG 또는 SCTG가 표준(KMW 1.4–3.3 mm 증가, Thoma 2014 SR), 이식재 없는 대안(PTF·MRARF·FFS)은 이환율 없으나 근거 수준 낮음; 이종 콜라겐 매트릭스(CM)는 이환율에서 유리, KMW 효과 열등. fAPF 후 KG 수축률 42.43%(Han 2

- `implants-soft-tissue-km-augmentation-techniques` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: Surgical technique selection for peri-implant keratinized mucosa (KM) augmentation depends on the clinical goal (width gain vs. volume/aesthetics), timing (implant placement vs. second-stage vs. maintenance), site (mandible posterior vs. maxillary anterior esthetic zone), and patient preference for donor morbidity. APF/vestibuloplasty + FGG or SCTG remains the gold-standard technique (KMW gain 1.4
  - ▸ 출발(`implants-soft-tissue-km-augmentation-techniques`) 세줄: 임플란트주위 각화점막(KM) 증대 술식 선택은 목표(폭 vs. 두께/심미), 타이밍(식립 시·2차 수술·유지관리), 부위(하악 구치 vs. 전치부 심미), 공여부 이환율 수용 여부에 따라 분기된다. APF/전정성형술+FGG 또는 SCTG가 표준(KMW 1.4–3.3 mm 증가, Thoma 2014 SR), 이식재 없는 대안(PTF·MRARF·FFS)은 이환율 없으나 근거 수준 낮음; 이종 콜라겐 매트릭스(CM)는 이환율에서 유리, KMW 효과 열등. fAPF 후 KG 수축률 42.43%(Han 2

- `implants-soft-tissue-km-augmentation-techniques` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: 임플란트주위 각화점막(KM) 증대 술식 선택은 목표(폭 vs. 두께/심미), 타이밍(식립 시·2차 수술·유지관리), 부위(하악 구치 vs. 전치부 심미), 공여부 이환율 수용 여부에 따라 분기된다. APF/전정성형술+FGG 또는 SCTG가 표준(KMW 1.4–3.3 mm 증가, Thoma 2014 SR), 이식재 없는 대안(PTF·MRARF·FFS)은 이환율 없으나 근거 수준 낮음; 이종 콜라겐 매트릭스(CM)는 이환율에서 유리, KMW 효과 열등. fAPF 후 KG 수축률 42.43%(Han 2021) 계획 필요; 골증대술 동시 시행이 KG 증가를 저해하지 않음(Han 2021, GEE). 재료는 2026 NMA(Avila-Ortiz, RCT 40편)에서 두께=CTG·폭=APF+FMG가 기준이며, 식립 시
  - ▸ 출발(`implants-soft-tissue-km-augmentation-techniques`) 세줄: 임플란트주위 각화점막(KM) 증대 술식 선택은 목표(폭 vs. 두께/심미), 타이밍(식립 시·2차 수술·유지관리), 부위(하악 구치 vs. 전치부 심미), 공여부 이환율 수용 여부에 따라 분기된다. APF/전정성형술+FGG 또는 SCTG가 표준(KMW 1.4–3.3 mm 증가, Thoma 2014 SR), 이식재 없는 대안(PTF·MRARF·FFS)은 이환율 없으나 근거 수준 낮음; 이종 콜라겐 매트릭스(CM)는 이환율에서 유리, KMW 효과 열등. fAPF 후 KG 수축률 42.43%(Han 2

- `implants-soft-tissue-km-augmentation-techniques` [overviews] (SOFT→papantonatou-2026-ctg-vs-vcmx-implant-placement-rct, 'disagree' · 불일치)
  - **근거 문장**: - *Thickness goal*: CTG stays the reference, as in Tavelli 2021, Valles 2022 and Tommasato 2024. ADM is the substitute with the closest at-placement estimate. VCMX is where the held evidence conflicts, and it now conflicts **within** the at-placement timing as well. Rios-Osorio 2025 (pairwise, 17 RCTs) found VCMX equal to CTG (MD 0.02 mm). The at-placement network here ranks VCMX last (0.89 mm bel
  - ▸ 출발(`implants-soft-tissue-km-augmentation-techniques`) 세줄: 임플란트주위 각화점막(KM) 증대 술식 선택은 목표(폭 vs. 두께/심미), 타이밍(식립 시·2차 수술·유지관리), 부위(하악 구치 vs. 전치부 심미), 공여부 이환율 수용 여부에 따라 분기된다. APF/전정성형술+FGG 또는 SCTG가 표준(KMW 1.4–3.3 mm 증가, Thoma 2014 SR), 이식재 없는 대안(PTF·MRARF·FFS)은 이환율 없으나 근거 수준 낮음; 이종 콜라겐 매트릭스(CM)는 이환율에서 유리, KMW 효과 열등. fAPF 후 KG 수축률 42.43%(Han 2
  - ▸ 대상(`papantonatou-2026-ctg-vs-vcmx-implant-placement-rct`) 세줄: 3군 무작위 임상시험(25명, 임플란트 32개, 상악 전치부): 식립 동시 볼륨안정 콜라겐 매트릭스 (Volume-stable Collagen Matrix, VCMX), 상피하 결합조직 이식 (Connective Tissue Graft, CTG), 무처치를 6개월 비교. 연조직 두께 증가폭은 VCMX(+1.64 mm)가 CTG(+0.93 mm)·대조(+0.28 mm)보다 **컸고**, 6개월 두께도 VCMX 2.55 mm > CTG 2.06 mm (p=0.026) > 대조 1.53 mm. 협측골 

- `high-insertion-torque-sign-flip-crestal-harm-overview` [overviews] (HIGH-no-target, '반박' · 반박)
  - **근거 문장**: > - Trisi(양, 110 Ncm)는 괴사 기전을 반박했지만, 측정한 것은 전체 골 접합과 제거 토크이고 치조정 특이 결과가 없다. Marconcini의 3년 치조정 결과는 그대로다. [확인]
  - ▸ 출발(`high-insertion-torque-sign-flip-crestal-harm-overview`) 세줄: 이 하위 종합은 모체 고삽입토크 종합의 앞 네 가지 핵심 기여를 담는다: 뼈 종류에 따른 토크 해석의 부호 반전, Faot의 비단조 구간, 치조정·하악에 국한된 손상, Lemos 무효 결과가 증거 부재인 이유. 같은 토크 값이 위축 하악에서는 좋은 고정의 표지이고 치유된 치밀골에서는 치조정 압박 용량이므로, 풀링 분석은 부호가 뒤집히는 값을 평균내며 손상은 하악 치조정에 몰린다. 토크를 배정한 인체 연구는 없고 전임상 연구들은 서로를 뒤집지 않고 범위를 좁히므로, 토크는 부위와 뼈 밀도 층 안에서

- `high-insertion-torque-sign-flip-crestal-harm-overview` [overviews] (HIGH-no-target, '반박' · 반박)
  - **근거 문장**: > - Coyac 2019(쥐 발치와, 오정합 배정): 골세포 사멸 영역, 미세골절, TRAP·카텝신 K 증가, 신생골 부재가 관찰되었다. Trisi의 반박은 보편적이지 않고 부위·크기에 한정되는 것으로 좁아진다. 다만 토크가 아니라 오정합을 배정했고 n과 수치가 없다. [확인]
  - ▸ 출발(`high-insertion-torque-sign-flip-crestal-harm-overview`) 세줄: 이 하위 종합은 모체 고삽입토크 종합의 앞 네 가지 핵심 기여를 담는다: 뼈 종류에 따른 토크 해석의 부호 반전, Faot의 비단조 구간, 치조정·하악에 국한된 손상, Lemos 무효 결과가 증거 부재인 이유. 같은 토크 값이 위축 하악에서는 좋은 고정의 표지이고 치유된 치밀골에서는 치조정 압박 용량이므로, 풀링 분석은 부호가 뒤집히는 값을 평균내며 손상은 하악 치조정에 몰린다. 토크를 배정한 인체 연구는 없고 전임상 연구들은 서로를 뒤집지 않고 범위를 좁히므로, 토크는 부위와 뼈 밀도 층 안에서

- `high-insertion-torque-sign-flip-crestal-harm-overview` [overviews] (HIGH-no-target, '뒤집' · 뒤집음)
  - **근거 문장**: > - Lemos 2020의 무효 결과(생존 RR 0.51, 95% CI 0.06–4.06; MBL MD 0.15 mm, CI −0.14–0.44)는 안전하다는 증거가 아니다. 신뢰구간이 20배 보호부터 4배 해로움까지 걸쳐 있고, 부호가 뒤집히는 모집단을 풀링했기 때문이다. 같은 시기의 Manfredini 2025는 반대로 50 Ncm 초과에서 MBL·퇴축·실패가 많다고 보고하지만 메타분석이 아니고 Lemos를 다루지도 않아 서로 모순이 아니다. [확인]
  - ▸ 출발(`high-insertion-torque-sign-flip-crestal-harm-overview`) 세줄: 이 하위 종합은 모체 고삽입토크 종합의 앞 네 가지 핵심 기여를 담는다: 뼈 종류에 따른 토크 해석의 부호 반전, Faot의 비단조 구간, 치조정·하악에 국한된 손상, Lemos 무효 결과가 증거 부재인 이유. 같은 토크 값이 위축 하악에서는 좋은 고정의 표지이고 치유된 치밀골에서는 치조정 압박 용량이므로, 풀링 분석은 부호가 뒤집히는 값을 평균내며 손상은 하악 치조정에 몰린다. 토크를 배정한 인체 연구는 없고 전임상 연구들은 서로를 뒤집지 않고 범위를 좁히므로, 토크는 부위와 뼈 밀도 층 안에서

- `high-insertion-torque-sign-flip-crestal-harm-overview` [overviews] (HIGH-no-target, '뒤집' · 뒤집음)
  - **근거 문장**: 같은 토크 값이 위축 하악에서는 좋은 고정의 표지이고 치유된 치밀골에서는 치조정 압박 용량이므로, 풀링 분석은 부호가 뒤집히는 값을 평균내며 손상은 하악 치조정에 몰린다.
  - ▸ 출발(`high-insertion-torque-sign-flip-crestal-harm-overview`) 세줄: 이 하위 종합은 모체 고삽입토크 종합의 앞 네 가지 핵심 기여를 담는다: 뼈 종류에 따른 토크 해석의 부호 반전, Faot의 비단조 구간, 치조정·하악에 국한된 손상, Lemos 무효 결과가 증거 부재인 이유. 같은 토크 값이 위축 하악에서는 좋은 고정의 표지이고 치유된 치밀골에서는 치조정 압박 용량이므로, 풀링 분석은 부호가 뒤집히는 값을 평균내며 손상은 하악 치조정에 몰린다. 토크를 배정한 인체 연구는 없고 전임상 연구들은 서로를 뒤집지 않고 범위를 좁히므로, 토크는 부위와 뼈 밀도 층 안에서

- `high-insertion-torque-sign-flip-crestal-harm-overview` [overviews] (HIGH-no-target, '뒤집' · 뒤집음)
  - **근거 문장**: 토크를 배정한 인체 연구는 없고 전임상 연구들은 서로를 뒤집지 않고 범위를 좁히므로, 토크는 부위와 뼈 밀도 층 안에서 해석해야 하는 상관 지표로 읽는다.
  - ▸ 출발(`high-insertion-torque-sign-flip-crestal-harm-overview`) 세줄: 이 하위 종합은 모체 고삽입토크 종합의 앞 네 가지 핵심 기여를 담는다: 뼈 종류에 따른 토크 해석의 부호 반전, Faot의 비단조 구간, 치조정·하악에 국한된 손상, Lemos 무효 결과가 증거 부재인 이유. 같은 토크 값이 위축 하악에서는 좋은 고정의 표지이고 치유된 치밀골에서는 치조정 압박 용량이므로, 풀링 분석은 부호가 뒤집히는 값을 평균내며 손상은 하악 치조정에 몰린다. 토크를 배정한 인체 연구는 없고 전임상 연구들은 서로를 뒤집지 않고 범위를 좁히므로, 토크는 부위와 뼈 밀도 층 안에서

- `high-insertion-torque-sign-flip-crestal-harm-overview` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: This is the load-bearing claim of the page, and it is what makes Faot and Aldahlawi stop contradicting each other.
  - ▸ 출발(`high-insertion-torque-sign-flip-crestal-harm-overview`) 세줄: 이 하위 종합은 모체 고삽입토크 종합의 앞 네 가지 핵심 기여를 담는다: 뼈 종류에 따른 토크 해석의 부호 반전, Faot의 비단조 구간, 치조정·하악에 국한된 손상, Lemos 무효 결과가 증거 부재인 이유. 같은 토크 값이 위축 하악에서는 좋은 고정의 표지이고 치유된 치밀골에서는 치조정 압박 용량이므로, 풀링 분석은 부호가 뒤집히는 값을 평균내며 손상은 하악 치조정에 몰린다. 토크를 배정한 인체 연구는 없고 전임상 연구들은 서로를 뒤집지 않고 범위를 좁히므로, 토크는 부위와 뼈 밀도 층 안에서

- `high-insertion-torque-sign-flip-crestal-harm-overview` [overviews] (HIGH-no-target, 'refut' · 반증)
  - **근거 문장**: ### 2. Faot's G3 paradox refutes dose-response directly
  - ▸ 출발(`high-insertion-torque-sign-flip-crestal-harm-overview`) 세줄: 이 하위 종합은 모체 고삽입토크 종합의 앞 네 가지 핵심 기여를 담는다: 뼈 종류에 따른 토크 해석의 부호 반전, Faot의 비단조 구간, 치조정·하악에 국한된 손상, Lemos 무효 결과가 증거 부재인 이유. 같은 토크 값이 위축 하악에서는 좋은 고정의 표지이고 치유된 치밀골에서는 치조정 압박 용량이므로, 풀링 분석은 부호가 뒤집히는 값을 평균내며 손상은 하악 치조정에 몰린다. 토크를 배정한 인체 연구는 없고 전임상 연구들은 서로를 뒤집지 않고 범위를 좁히므로, 토크는 부위와 뼈 밀도 층 안에서

- `high-insertion-torque-sign-flip-crestal-harm-overview` [overviews] (HIGH-no-target, 'refut' · 반증)
  - **근거 문장**: Trisi refuted the **mechanism** Marconcini proposed (osseocompression → ischemia → necrosis → resorption): at 110 Ncm in dense sheep cortical bone there was no osteocyte lacunar emptying and no avascular necrotic zone. Marconcini's **outcome** (3-year crestal MBL and recession) is untouched by that. A finding of "no necrosis" does not license "no crestal bone loss," because necrosis was never the 
  - ▸ 출발(`high-insertion-torque-sign-flip-crestal-harm-overview`) 세줄: 이 하위 종합은 모체 고삽입토크 종합의 앞 네 가지 핵심 기여를 담는다: 뼈 종류에 따른 토크 해석의 부호 반전, Faot의 비단조 구간, 치조정·하악에 국한된 손상, Lemos 무효 결과가 증거 부재인 이유. 같은 토크 값이 위축 하악에서는 좋은 고정의 표지이고 치유된 치밀골에서는 치조정 압박 용량이므로, 풀링 분석은 부호가 뒤집히는 값을 평균내며 손상은 하악 치조정에 몰린다. 토크를 배정한 인체 연구는 없고 전임상 연구들은 서로를 뒤집지 않고 범위를 좁히므로, 토크는 부위와 뼈 밀도 층 안에서

- `high-insertion-torque-sign-flip-crestal-harm-overview` [overviews] (HIGH-far→coyac-2019-preclinical-model-links-osseo-densification-misfit, 'refut' · 반증)
  - **근거 문장**: Trisi's refutation was, until now, unopposed within this cluster: the one study that assigned its mechanical exposure by design looked for osteocyte death at 110 Ncm and did not find it. [[implants/coyac-2019-preclinical-model-links-osseo-densification-misfit|Coyac et al. 2019]] (rat maxillary extraction sockets, minimal-misfit control vs high-misfit test) is the **second study in this cluster to 
  - ▸ 출발(`high-insertion-torque-sign-flip-crestal-harm-overview`) 세줄: 이 하위 종합은 모체 고삽입토크 종합의 앞 네 가지 핵심 기여를 담는다: 뼈 종류에 따른 토크 해석의 부호 반전, Faot의 비단조 구간, 치조정·하악에 국한된 손상, Lemos 무효 결과가 증거 부재인 이유. 같은 토크 값이 위축 하악에서는 좋은 고정의 표지이고 치유된 치밀골에서는 치조정 압박 용량이므로, 풀링 분석은 부호가 뒤집히는 값을 평균내며 손상은 하악 치조정에 몰린다. 토크를 배정한 인체 연구는 없고 전임상 연구들은 서로를 뒤집지 않고 범위를 좁히므로, 토크는 부위와 뼈 밀도 층 안에서

- `high-insertion-torque-sign-flip-crestal-harm-overview` [overviews] (HIGH-no-target, 'refut' · 반증)
  - **근거 문장**: 2. **Both results can be true simultaneously.** Trisi: sheep **mandibular cortical** bone, torque 110 vs 10 Ncm, 1–6 weeks. Coyac: rat **maxillary extraction socket**, misfit magnitude unstated, early. Different bed, different exposure, different magnitude. The consequence is that **Trisi's refutation of the necrosis mechanism narrows from universal to bed- and magnitude-bounded** — it no longer l
  - ▸ 출발(`high-insertion-torque-sign-flip-crestal-harm-overview`) 세줄: 이 하위 종합은 모체 고삽입토크 종합의 앞 네 가지 핵심 기여를 담는다: 뼈 종류에 따른 토크 해석의 부호 반전, Faot의 비단조 구간, 치조정·하악에 국한된 손상, Lemos 무효 결과가 증거 부재인 이유. 같은 토크 값이 위축 하악에서는 좋은 고정의 표지이고 치유된 치밀골에서는 치조정 압박 용량이므로, 풀링 분석은 부호가 뒤집히는 값을 평균내며 손상은 하악 치조정에 몰린다. 토크를 배정한 인체 연구는 없고 전임상 연구들은 서로를 뒤집지 않고 범위를 좁히므로, 토크는 부위와 뼈 밀도 층 안에서

- `primary-vs-secondary-implant-healing-closure-overview` [overviews] (HIGH-far→pachipulusu-2018-primary-secondary-closure-third-molar, 'contradict' · 반박·충돌)
  - **근거 문장**: - [[suture-wound-closure/pachipulusu-2018-primary-secondary-closure-third-molar]] (RCT, n=60, 30/arm): secondary closure gave significantly less pain and swelling and greater mouth opening (p<0.05), with no difference in periodontal healing at 6 months (alveolar osteitis in 1 secondary-closure patient, 3.3%). The frontmatter records a `contradicts` edge to Takadoum.
  - ▸ 출발(`primary-vs-secondary-implant-healing-closure-overview`) 세줄: "임플란트 봉합에 1차(일차) 힐링이 낫나, 2차(개방) 힐링이 낫나"라는 chairside 질문을, 매복 사랑니 봉합 군과 분리해 임플란트 개방치유 문헌만으로 답한다 — 둘은 다른 질문에 답하고 둘째는 임플란트로 전이되지 않는다. **즉시식립(IIP)·치조제 보존술(ARP)·막 기반 GBR 전체를 관통해, 억지로 만들어낸 무장력 일차봉합이 우위라는 근거는 없다.** RCT 1편(n=46명/48개)에서 개방치유가 12개월 분홍 심미 지수(PES)에서 유의하게 우수(MD 1.49, 95% CI 0.

- `primary-vs-secondary-implant-healing-closure-overview` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: 1. **No implant RCT demonstrates that open healing reduces infection or major complications.** The implant literature measures esthetic and dimensional outcomes. The morbidity evidence lives entirely in the third-molar cluster, where the largest trial found equivalence (Takadoum 2022) and the smaller ones found advantage (Pachipulusu 2018) — a genuine unresolved conflict, flagged by a `contradicts
  - ▸ 출발(`primary-vs-secondary-implant-healing-closure-overview`) 세줄: "임플란트 봉합에 1차(일차) 힐링이 낫나, 2차(개방) 힐링이 낫나"라는 chairside 질문을, 매복 사랑니 봉합 군과 분리해 임플란트 개방치유 문헌만으로 답한다 — 둘은 다른 질문에 답하고 둘째는 임플란트로 전이되지 않는다. **즉시식립(IIP)·치조제 보존술(ARP)·막 기반 GBR 전체를 관통해, 억지로 만들어낸 무장력 일차봉합이 우위라는 근거는 없다.** RCT 1편(n=46명/48개)에서 개방치유가 12개월 분홍 심미 지수(PES)에서 유의하게 우수(MD 1.49, 95% CI 0.

- `ridge-split-expansion-technique-selection-overview` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: López-Valverde 2025 pools expansion + compaction + densification together for the narrow (≤2.5 mm) crest and finds all three favour the experimental group for **bone density** (SMD −0.71, p=0.002, homogeneous/trustworthy), **crestal expansion** (SMD −1.12, p=0.04, but I²≥75%), and **ISQ** (SMD −8.88, p=0.0005, but I²=96%) — with the honest caveat that the bone-density signal is homogeneous but res
  - ▸ 출발(`ridge-split-expansion-technique-selection-overview`) 세줄: 11개 위키 페이지 종합 — 치조제 분할·확장술(Alveolar Ridge Split, ARS/RS)은 공여부 없이 폭 +3.3–3.7 mm·생존율 ~98–99%를 신뢰성 있게 달성하며(Lin 2023 SR+MA), 대안 대비 골증대량 서열은 골유도재생술(GBR) 4.04 > 치조제 분할술(RS) 3.66 > 골밀도화(OD) 2.15 mm이나(Vorovenci 2024, P=0.002) 생존율은 98–99.7%로 유의차가 없다. 술식 선택 기준: 시작 골폭(가장 좁으면 RS, 저밀도골 D3–D4이

- `zirconia-chairside-adjustment-polishing-overview` [overviews] (HIGH-no-target, 'Contradict' · 반박·충돌)
  - **근거 문장**: ## Axis 3 — Phase Transformation: Contradictory Detection, Consistent Direction
  - ▸ 출발(`zirconia-chairside-adjustment-polishing-overview`) 세줄: 이 종합 페이지는 모놀리식 지르코니아 (Monolithic Zirconia) 체어사이드 교합조정 후 마무리 방법에 관한 보유 40편(실험실 36·서술 리뷰 1·전향 임상 1·RCT 1·실험실 연구 SR 1)을 표면조도 (Ra)·굴곡강도·상변태 (t→m)·색/투광성·실무 프로토콜(키트·회전속도·발열·멸균) 5축으로 정리한다. 다이아몬드 버 연삭 후 지르코니아 전용 키트 연마는 조도를 글레이즈 수준 이하(Ra ~0.2–0.5 µm)로 되돌리고 강도도 가장 높은 반면, 조정 후 재글레이징은 강도 최저(

- `tmj-dislocation-recurrence-prevention-overview` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: ### 2.2 Dextrose prolotherapy — a real contradiction, resolved by comparator
  - ▸ 출발(`tmj-dislocation-recurrence-prevention-overview`) 세줄: 이 하위 종합은 모체 TMJ 탈구 종합의 Axis 2, 재발 예방을 담는다. 자가혈 주입과 4주 고정의 조합이 가장 강한 결과(재발 0/16)이고, 덱스트로스 프롤로테라피는 비통제 시리즈에서만 양성이며 위약 대비에서는 효과가 없었고, 보툴리눔 독소는 승인 범위가 가장 넓지만 대조 근거가 가장 얇다. 무작위 수술 시험이 없어 수술은 비수술 치료 실패 후에 하며 허약한 환자에서는 예후 점검이 필요하다.

- `vitamin-d-osseointegration-implant-overview` [overviews] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: Vitamin D is biologically tied to bone metabolism (calcium homeostasis, osteoblast differentiation, immunomodulation), so a pro-osseointegration role is mechanistically plausible. This page draws on 11 papers spanning the full evidence ladder, and they do **not** all agree. This page resolves the apparent contradiction.
  - ▸ 출발(`vitamin-d-osseointegration-implant-overview`) 세줄: 비타민 D[25(OH)D]와 임플란트 골유착(Osseointegration) 11편(우산형 1·SR 3·주제범위 고찰 1·RCT 1·전향 2·후향 1·서사적 종설 2) 종합 — 기전/동물·SR/MA·사람 임상 근거 사다리 전반; Tallon 2024 우산형 고찰은 메타분석 부재·기준치·용량·결과지표 불일치를 명시. 동물·기전 근거는 일관되게 양성; 사람 근거는 결핍 중증도에 따라 갈림 — 양성 신호가 중증 결핍(<10~20 ng/mL)+동반위험에 몰림(Mohsen 2024: 실패율 <10 ng/m

- `rct-protocol-comprehensive` [overviews] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: - **근단 개통성(Apical Patency, AP) 유지**: 형성 중 #10 K-file을 근단 수축부까지 반복 통과시켜 근단 폐쇄를 방지. AP 유지 시 장기 치유율 **약 2배**(Kuzhanchinathan 2024 SR, 5편·4370근관, 5편 중 3편 유의, RCT 1편 → 근거 제한적). 목표는 **해부학적 개통성**(원래 형태 존중)이지 근단 너머 강압 삽입인 시술적 개통성이 아님(Ishizaki 2026). 술후 통증 악화 우려는 최신 메타분석에서 지지되지 않으나 개별 연구는 상충 → 근단 밖 압출을 최소화하는 선에서 "노력하되 강압하지 않는다". 달성 실패가 곧 실패 예후는 아님.
  - ▸ 출발(`rct-protocol-comprehensive`) 세줄: 근관치료 정립 프로토콜 5단계: ①TEC 직선접근(표준) → ②보존적 NiTi 형성(세정 접근로 확보, 기구는 벽의 10–80% 미준비; 해부학적 근단 개통성 유지) → ③EAL 기반 작업장 측정(진단 종속: 전치 −0.85mm·구치 −0.70mm; 괴사+AP는 근첨 근접) → ④NaOCl+PUI+EDTA 세정(활성화 필수, CNI 단독 금지) → ⑤AC까지 dense 충전(extrusion 없음, 기법은 장기 동등). 최종 보철 밀폐가 주요 예후 인자(Llena 2020); 충전 기법은 3년 이

- `ian-nerve-injury-management-overview` [overviews] (SOFT→padmanabhan-2020-neurosensory-disturbance-mandibular-implant-ma, 'disagree' · 불일치)
  - **근거 문장**: **Do not cite "anterior implants carry a higher nerve-injury risk."** [[oral-surgery/nerve-injury/padmanabhan-2020-neurosensory-disturbance-mandibular-implant-ma]] (SR+MA, 9 prospective studies, n=2,112) pooled mandibular-implant neurosensory disturbance at 105/2,112 (crude 4.9%; 13.50/100 person-years, I² 99.8%) with recovery 51.30/100 person-years and persistent NSD 18.67/100 person-years. Its h
  - ▸ 출발(`ian-nerve-injury-management-overview`) 세줄: 25편 종합(SR/SR+MA 5, RCT 1, 서술 리뷰 6, 증례보고/증례군 4, 후향적 3, 단면 CBCT 1, 동물/전임상 5): 임플란트·사랑니·하악 전달마취·악교정 수술 후 하치조신경(IAN)/설신경(LN) 손상의 역학·Seddon/Sunderland 분류·3대 원인 경로(임플란트·발치·마취 차단술)·이공 사이 부위(전방고리 vs 절치관)·시간 기반 관리(36시간 창과 그 경계조건)·약물(덱사메타손·비타민 B12·메틸코발라민·은행잎)·광생물조절(PBM)·전임상 재생 프런티어(치수줄기세포 
  - ▸ 대상(`padmanabhan-2020-neurosensory-disturbance-mandibular-implant-ma`) 세줄: 체계적 문헌고찰 + 메타분석 (PRISMA; 전향적 연구 9편 — 비무작위 7편·무작위 임상시험 2편; 하악 임플란트 환자 n = 2,112명, 1990–2019) — 신경감각장애 (Neurosensory Disturbance, NSD) 발생률, 전방 vs 후방 위험, 회복률 평가. 2,112명 중 105명(조율 4.9%)에서 NSD 발생; Poisson 통합 발생률 13.50/100 인년 (95% CI 10.98–16.03, I² = 99.8%), 회복률 51.30/100 인년 (31.2–71.

- `nccl-etiology-diagnosis-management-overview` [overviews] (HIGH-no-target, '반박' · 반박)
  - **근거 문장**: > - 병인: stress(abfraction)·friction(abrasion)·biocorrosion(erosion)의 case-specific 다인성 조합. 교합응력 단독원인설은 임상적으로 미입증 — SR 3편이 충돌(Senna 2012·Silva 2013 연관 약함 / Duangthip 2017 81% 연관 but lab 가중 / Dioguardi 2024 scoping 확정·반박 불가).
  - ▸ 출발(`nccl-etiology-diagnosis-management-overview`) 세줄: 비우식성 치경부 병소(Noncarious Cervical Lesion, NCCL) 43편 종합 — 병인은 다인성이며 abfraction 단독원인설은 미입증: SR 3편이 충돌하고, 최초 16년 코호트(Giller 2024)는 교합 마모(Occlusal Wear, OW)–NCCL이 횡단면으로는 연관(OR 1.74)되나 종단으로는 진행을 예측하지 못함(OR 1.14, 비유의)을 보였다; 상아질 과민증(Dentin Hypersensitivity, DH)의 교정 가능한 연관인자는 식후 즉시 칫솔질·미백치

- `nccl-etiology-diagnosis-management-overview` [overviews] (HIGH-no-target, '반박' · 반박)
  - **근거 문장**: - "교합응력→abfraction"이 모든 NCCL의 주원인이라는 강한 주장은 임상적으로 미입증이다. SR 근거가 갈리고(Senna 2012·Silva 2013 연관 약함 / Duangthip 2017 81% 연관 but lab 가중 / Dioguardi 2024 확정·반박 불가), **최초의 장기 종단 코호트(Giller 2024)는 횡단면 연관(OR 1.74)을 재현하면서도 16년 종단 연관(OR 1.14, CI 0.99–1.30)은 유의하지 않았다** — 공존은 확실, 인과·진행 예측은 미입증. 단 종단 분석(226명·718치아)은 검정력이 부족할 수 있어 "약한 효과 없음"을 증명한 것은 아니다. [확인 — SR 충돌 + 코호트]
  - ▸ 출발(`nccl-etiology-diagnosis-management-overview`) 세줄: 비우식성 치경부 병소(Noncarious Cervical Lesion, NCCL) 43편 종합 — 병인은 다인성이며 abfraction 단독원인설은 미입증: SR 3편이 충돌하고, 최초 16년 코호트(Giller 2024)는 교합 마모(Occlusal Wear, OW)–NCCL이 횡단면으로는 연관(OR 1.74)되나 종단으로는 진행을 예측하지 못함(OR 1.14, 비유의)을 보였다; 상아질 과민증(Dentin Hypersensitivity, DH)의 교정 가능한 연관인자는 식후 즉시 칫솔질·미백치

- `implant-failure-mbl-risk-factors-overview` [overviews] (HIGH-no-target, '뒤집' · 뒤집음)
  - **근거 문장**: > **모범답안**: 이 오버뷰는 **경사 임플란트의 MBL 패널티는 시간 의존적**임을 보여준다. malak-2024(메타분석): 단기 NS → 3년 +0.08mm(유의) → 장기 +0.18mm(유의)로 시간이 지날수록 차이가 커진다. del-fabbro 연구진 자체 데이터도 2014년(≥3년, P=.30, NS) → 2022년(3–18년, P<.0001, 축방향 MBL 적음)으로 뒤집혔다. 따라서 "단기에 차이 없다"는 2017년 SR은 **추적기간이 짧은 연구 종합**이라는 한계를 갖는다. 경사 vs 축방향의 **실패 위험은 동일(RR=1.02)**이지만 장기 MBL 관리를 위해서는 이 시간 의존성을 고려해야 한다.
  - ▸ 출발(`implant-failure-mbl-risk-factors-overview`) 세줄: 후기(정착 후) 임플란트 실패·변연골소실(MBL) 관련 논문 **24편** 종합 — 로딩 전 조기실패는 [[overviews/early-implant-failure-risk-prevention-overview]]와 상호보완. 우산리뷰 10편을 축으로 삼되, **우산리뷰는 등급만 매기고 효과크기를 안 주므로** 그 아래 1차 SR+MA·코호트 층을 함께 싣고, 여기에 위험인자 차이값을 읽을 **기준선**(kumar-2021, 1년 pooled MBL 0.56 mm)을 더한다. 가장 광범위한 우산리뷰

- `topical-anesthetic-injection-pain-overview` [overviews] (HIGH-no-target, '뒤집' · 뒤집음)
  - **근거 문장**: > - 명제5 (2026 갱신): 치주기구조작 맹검 RCT(Cabral 2026, n=76)는 명제2를 **부분적으로 뒤집는다** — 감온성 겔(Oraqix)과 컴퓨터제어 주사 간 **통증강도는 동등**(NRS-11 중앙값 0 vs 1, P>0.05)이나 **보충마취 필요율은 100% vs 24%(P<0.001)**. 즉 Wambier의 결론 중 재현되는 축은 통증강도가 아니라 **rescue·신뢰도**다. [확인]
  - ▸ 출발(`topical-anesthetic-injection-pain-overview`) 세줄: 9편 종합: 표면마취제는 위약 대비 needle·주사 통증을 줄이나(농도 의존, 5%→20%; Khongkhunthian 2018; 정맥 천자 전 EMLA 이중맹검 RCT에서도 재현 — 통증 2.0 vs 2.8, p=0.002, 기립내성 보존; Hockin 2023) 그 위약 대비 우위의 확실성은 GRADE low이고 표준 농도 위로의 증량은 trivial(20% vs 10% benzocaine RR 0.93, moderate; Miroshnychenko 2023 SR+MA), 제제 간 비교는 비

- `juarez-lopez-2023-etiological-factors-molar-incisor-hypomineralization` [pediatric-dentistry] (HIGH-no-target, 'refut' · 반증)
  - **근거 문장**: - Definitively refutes prematurity and cesarean delivery as significant independent risk factors for MIH
  - ▸ 출발(`juarez-lopez-2023-etiological-factors-molar-incisor-hypomineralization`) 세줄: PRISMA 등록 SR+MA (40편 정성 · 25편 정량; 44,037명) — 산모 임신 중 질환 (OR 4.03), 저체중 출생 (OR 1.23), 영아기 전신질환 (OR 4.06), 항생제 복용 (OR 1.76), 고열 (OR 1.48)이 구치-절치 법랑질 저석회화증 (Molar-Incisor Hypomineralization, MIH)과 유의하게 관련함. 미숙아 출산·제왕절개·호흡기 질환은 유의한 연관 없음; 고이질성(I²=54–96%)으로 효과 추정의 정밀도 제한. MIH는 다인자성 — 

- `fickl-2011-bone-loss-after-full-thickness-and` [suture-wound-closure] (HIGH-far→periosteal-elevation-alveolar-blood-supply-overview, 'counterpoint' · 반대 논점)
  - **근거 문장**: - [[overviews/periosteal-elevation-alveolar-blood-supply-overview]] — 19-paper synthesis concluding that periosteum sparing does not translate into bone gain in humans; this dog study adds a native-tooth, partial-versus-full-thickness counterpoint for cross-paper judgment.
  - ▸ 출발(`fickl-2011-bone-loss-after-full-thickness-and`) 세줄: 동물실험 (비글견 5마리, 분할구강 (Split-Mouth) 설계) — 하악 제2소구치 근심치근 위에 부분층 판막 (Partial-Thickness Flap, PTF) 또는 전층 판막 (Full-Thickness Flap, FTF)을 거상하고 치조정 높이에 노치를 표시한 뒤 4개월 후 조직계측 (Histometry)으로 평가함. 두 판막 모두 수직골소실 (Vertical Bone Loss)과 파골세포 (Osteoclast) 활성 증가를 유도; 부분층 판막이 전층 판막보다 대체로 적은 골소실을 보였

- `wu-2018-submerged-nonsubmerged-internal-hexagonal` [implants] (HIGH-no-target, 'overturn' · 결론 뒤집음)
  - **근거 문장**: - **Supersession check: no.** Nothing held in this wiki is overturned by this cohort; on this axis it is the *weaker* evidence. No `superseded_by` is set.
  - ▸ 출발(`wu-2018-submerged-nonsubmerged-internal-hexagonal`) 세줄: 5년 후향적 코호트(중산대학교 광화구강医学院·부속구강병원·샤먼시강구병원, 중국) — 즉시 식립한 골수준(Bone-Level) 내부 육각형 연결(Internal Hexagonal Connection) 임플란트 XiVE S plus 114개를 환자 72명에서 5년간 추적, 침습식(Submerged) 대 비침습식(Nonsubmerged) 치유를 비교하고 유도골재생술(Guided Bone Regeneration, GBR) 적용·식립 부위(Implant Site)·길이(Implant Length)·지름(I

- `wu-2018-submerged-nonsubmerged-internal-hexagonal` [implants] (SOFT→mortazavi-2021-bone-loss-tissue-bone-level-implants, 'disagree' · 불일치)
  - **근거 문장**: This is the primary-study anchor for a figure the wiki currently holds only second-hand: [[wiki/implants/mbl/mortazavi-2021-bone-loss-tissue-bone-level-implants]] tabulates "Wu 2018 | BL, 114 implants | 1.2mm (yr 1) + 0.78mm (yr 1–5) | 5 yr" as one of its 38 trials, yet no page in this wiki owns those numbers or reports the MBL-by-protocol breakdown the paper's title promises. More importantly, it
  - ▸ 출발(`wu-2018-submerged-nonsubmerged-internal-hexagonal`) 세줄: 5년 후향적 코호트(중산대학교 광화구강医学院·부속구강병원·샤먼시강구병원, 중국) — 즉시 식립한 골수준(Bone-Level) 내부 육각형 연결(Internal Hexagonal Connection) 임플란트 XiVE S plus 114개를 환자 72명에서 5년간 추적, 침습식(Submerged) 대 비침습식(Nonsubmerged) 치유를 비교하고 유도골재생술(Guided Bone Regeneration, GBR) 적용·식립 부위(Implant Site)·길이(Implant Length)·지름(I
  - ▸ 대상(`mortazavi-2021-bone-loss-tissue-bone-level-implants`) 세줄: 체계적 고찰 (SR, 38개 임상시험) — 골수준 (Bone-Level, BL) vs 조직수준 (Tissue-Level, TL) 임플란트의 변연골소실 (Marginal Bone Loss, MBL) 비교. 높은 이질성으로 BL-TL 직접 판정 불가; 플랫폼 스위칭 (Platform Switching)이 MBL을 0.7–2.5 mm → 0.12–0.29 mm로 감소; 모스 테이퍼 연결이 세균 침투 최소; SLActive 표면이 초기 골소실 최소; 전체 MBL의 대부분이 1년 내 발생. 플랫폼 스위칭·

- `wu-2018-submerged-nonsubmerged-internal-hexagonal` [implants] (AMBIG→al-amri-2016-crestal-bone-loss-submerged, 'disagree' · 불일치)
  - **근거 문장**: This is the primary-study anchor for a figure the wiki currently holds only second-hand: [[wiki/implants/mbl/mortazavi-2021-bone-loss-tissue-bone-level-implants]] tabulates "Wu 2018 | BL, 114 implants | 1.2mm (yr 1) + 0.78mm (yr 1–5) | 5 yr" as one of its 38 trials, yet no page in this wiki owns those numbers or reports the MBL-by-protocol breakdown the paper's title promises. More importantly, it
  - ▸ 출발(`wu-2018-submerged-nonsubmerged-internal-hexagonal`) 세줄: 5년 후향적 코호트(중산대학교 광화구강医学院·부속구강병원·샤먼시강구병원, 중국) — 즉시 식립한 골수준(Bone-Level) 내부 육각형 연결(Internal Hexagonal Connection) 임플란트 XiVE S plus 114개를 환자 72명에서 5년간 추적, 침습식(Submerged) 대 비침습식(Nonsubmerged) 치유를 비교하고 유도골재생술(Guided Bone Regeneration, GBR) 적용·식립 부위(Implant Site)·길이(Implant Length)·지름(I

- `esposito-2009-1-vs-2-stage-implant-placement-cochrane` [implants] (HIGH-far→verma-2024-comparison-bone-loss-submerged-nonsubmerged, 'Contradict' · 반박·충돌)
  - **근거 문장**: - [[implants/mbl/verma-2024-comparison-bone-loss-submerged-nonsubmerged]] — 2024 RCT (30 implants): submerged healing had significantly less MBL (0.18 mm) vs non-submerged anatomical healing abutment (0.34 mm) at 3 months. Contradicts the "no MBL difference" trend of earlier SRs.
  - ▸ 출발(`esposito-2009-1-vs-2-stage-implant-placement-cochrane`) 세줄: 코크란 체계적 문헌고찰(2009년 1월까지 검색): 1단계(비매몰형/transmucosal) vs 2단계(매몰형/submerged) 임플란트 식립 비교. RCT 5편(239명; Barber 1996, Heijdenrijk 2002, Cecchinato 2004, Becktor 2007, Cordaro 2009) 포함, 환자 단위 메타분석에서 보철 실패 RR 1.87(95% CI 0.33–10.40)·임플란트 실패 RR 1.39(0.59–3.27) 모두 유의차 없음(GRADE moderate) — 

- `yang-2024-implant-diameter-tapered-stress-insertion` [implants] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: 테이퍼 임플란트가 높은 IT를 내는 임상 관찰에 기계적 설명 제공 — 방사형 간섭이 응력장을 확대한다는 기전으로, 임상 문헌의 IT-1차 안정성-골 응력 상충관계와 거시형태를 연결.
  - ▸ 출발(`yang-2024-implant-diameter-tapered-stress-insertion`) 세줄: In vitro 삽입 실험 + 3D 명시적 FEA(Nobel Biocare 병렬벽 2종·테이퍼 2종, Ø3.5·4.3mm, PU 폼): 정규화 삽입 토크는 테이퍼 설계가 지배(β₂=0.93), 원시 삽입 토크는 직경이 더 크게 기여(β₁=0.78). 테이퍼가 유효 접촉압도 지배(β₂=0.97); 테이퍼 임플란트는 병렬벽 대비 나사산에서 더 멀리 압축 응력을 분산; FEA는 2D-DIC로 검증, 전 회귀모델 R²≥0.77. 테이퍼 임플란트가 높은 IT를 내는 임상 관찰에 기계적 설명 제공 — 방사형

- `hussein-2019-thread-depth-implant-shape-stress-mandible-fea` [implants] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: 거시 형태(macrogeometry) 선택은 안정성과 응력의 상충 관계 — taper는 초기 안정성 목적으로 선택되지만(본 연구 미검증 [추론]) 변연골 응력이 높음, 두 목표의 균형이 필요.
  - ▸ 출발(`hussein-2019-thread-depth-implant-shape-stress-mandible-fea`) 세줄: 3D 유한요소분석(Finite Element Analysis, FEA) — 하악 전·후방에서 tapered vs cylindrical 임플란트 형태와 나사산 깊이 비교. 모든 모델에서 임플란트 경부의 변연 피질골(crestal cortical bone)에 최대 폰 미세스 응력(von Mises stress) 집중; tapered body가 모든 골 유형에서 cylindrical보다 최대 응력 높음; 분포 패턴은 모든 모델에서 같았고 0.25 mm 나사산 깊이에서 최대 응력이 가장 높음. 거시 형태

- `jo-2026-structure-property-function-tinzr-alloy` [implants] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: This paper couples a materials characterization arm with a 12-month randomized clinical trial to argue that a β-type Ti-Nb-Zr alloy is a mechanically superior alternative to the cold-worked Grade 4 cpTi that dominates current implant manufacturing. The bench data are internally consistent: Nb 40-41 wt% and Zr 7-7.5 wt% are homogeneously distributed, the β-phase microstructure is finer than MG4T's 
  - ▸ 출발(`jo-2026-structure-property-function-tinzr-alloy`) 세줄: 벤치 + 무작위 단일맹검 대조 임상시험 (J Funct Biomater 2026;17:96, 한림대·분당서울대; 80명 등록·77명 분석): β형 티타늄-니오븀-지르코늄 (Ti-Nb-Zr, TNZ) 임플란트 합금 vs 냉간가공 개량 4등급 상용순티타늄 (Modified Grade 4 Titanium, MG4T). TNZ는 인장강도 1,139 vs 900 MPa, 피로수명 약 106만 vs 25만 사이클로 우수하면서 탄성계수 (Elastic Modulus)는 75 vs 110 GPa로 낮았고, 12

- `alramli-2026-submerged-transmucosal-gbr-implant` [implants] (HIGH-no-target, '반박' · 반박)
  - **근거 문장**: 임상 함의: 동시 GBR 시행 시 서브머지드 치유와 치통점막 치유 중 골 결과 손상 없이 임상 선호에 따라 선택 가능하다. 서브머지드 치유가 최적 골재생에 필수라는 가정을 1수준 근거로 반박한다.
  - ▸ 출발(`alramli-2026-submerged-transmucosal-gbr-implant`) 세줄: 알람리 등(2025)은 ≥2 mm 치관부 골 노출로 동시 유도골재생술(Guided Bone Regeneration, GBR)이 필요한 단일 임플란트 환자 28명을 서브머지드(덮기 나사+판막 봉합) 대 치통점막(힐링 어버트먼트 점막 관통) 치유로 무작위 배정하고 즉시(T0)·4개월(T1) CBCT로 평가했다. 동시 GBR에서 두 치유 방식을 직접 비교한 최초의 CBCT RCT다. 1차 결과(수직골 획득, VGAIN) 및 모든 2차 결과(결손 해소, 방사선 수직 결손 높이, 방사선 골 두께)에서 양군

- `leblebicioglu-kurtulus-2022-fea-implant-design-bone-density-stress` [implants] (HIGH-no-target, 'contrary to' · 상반된 결과)
  - **근거 문장**: The study extends the cortical-thickness and macrogeometry story from primary stability into the functional loading phase, providing a biomechanical rationale for design selection in low-density sites — limited by idealized static loading and homogeneous material assumptions, and the abstract also reports that with straight abutments stress decreased as bone density decreased, contrary to its over
  - ▸ 출발(`leblebicioglu-kurtulus-2022-fea-implant-design-bone-density-stress`) 세줄: 3D 유한요소분석 (Finite Element Analysis, FEA; 임플란트 2종 × 골유형 D1–D4 × 지대주 각도 2종, 30° 경사 200 N 하중): 골소주 밀도 감소·피질골 두께 감소 시 임플란트 주위 응력 최고 — D4 저밀도골 + 얇은 피질골에서 응력 최대. 나사산 디자인 및 지대주 각도가 골·임플란트 응력 크기·분포를 독립적으로 변화; 모든 골유형에서 치조정 피질층에서 최고 응력. 초기 안정성에서 이미 알려진 피질골 두께·거시적 설계의 중요성이 기능적 하중 단계까지 연장됨을 

- `leblebicioglu-kurtulus-2022-fea-implant-design-bone-density-stress` [implants] (HIGH-no-target, '상반된' · 상반)
  - **근거 문장**: 초기 안정성에서 이미 알려진 피질골 두께·거시적 설계의 중요성이 기능적 하중 단계까지 연장됨을 보여줌 — 저밀도 부위의 임플란트 설계 선택의 생역학적 근거 제공; 이상화된 정적 하중·균질 재료 가정이 한계이며, 초록에는 직선 지대주에서 골밀도가 낮을수록 응력이 감소했다는 상반된 서술도 있음.
  - ▸ 출발(`leblebicioglu-kurtulus-2022-fea-implant-design-bone-density-stress`) 세줄: 3D 유한요소분석 (Finite Element Analysis, FEA; 임플란트 2종 × 골유형 D1–D4 × 지대주 각도 2종, 30° 경사 200 N 하중): 골소주 밀도 감소·피질골 두께 감소 시 임플란트 주위 응력 최고 — D4 저밀도골 + 얇은 피질골에서 응력 최대. 나사산 디자인 및 지대주 각도가 골·임플란트 응력 크기·분포를 독립적으로 변화; 모든 골유형에서 치조정 피질층에서 최고 응력. 초기 안정성에서 이미 알려진 피질골 두께·거시적 설계의 중요성이 기능적 하중 단계까지 연장됨을 

- `gehrke-2026-influence-reduced-cortical-bone-compression` [implants] (HIGH-no-target, '뒤집' · 뒤집음)
  - **근거 문장**: 임상적으로는 이 모델에서 IT가 낮은 디자인이 오히려 더 잘 치유됐으나, 3 mm 비임상 규격·21일 토끼 모델이며 저자가 압축 감소만으로 개선 효과를 단일 인과 귀속하지 못하고 치유챔버 고유의 혈전 안정성·핍토탁시스·접촉유도 효과와 구분하지 못하므로 토크-안정성 관계를 뒤집기보다 정밀화하는 결과임.
  - ▸ 출발(`gehrke-2026-influence-reduced-cortical-bone-compression`) 세줄: 체외+체내 결합 전임상 연구: 상용 순수 티타늄(grade IV) 프로토타입 임플란트 40개(직경 3 × 길이 6 mm)를 Control(일반 원통형 거시형태) vs Test(치유챔버 보유 거시형태)로 배분, 폴리우레탄 합성골 블록에서 삽입토크 (Insertion Torque, IT) 측정(그룹당 n = 10) 후 토끼 경골에서 21일 관찰(5마리, 1개체 내 짝설계, 그룹당 n = 10). Test군이 IT를 유의하게 낮췄으나(5.70 ± 0.85 vs 8.01 ± 0.82 Ncm, p < 0.

- `s41598-021-90142-5` [implants] (HIGH-no-target, 'refut' · 반증)
  - **근거 문장**: This PRISMA-compliant systematic review compiled all quantitative in vivo evidence (25 studies: 1 human post-mortem, 24 animal) relating micromotion at the bone-implant interface to osseointegration outcomes. The search covered PubMed, Scopus, and Web of Science through November 2020. While osseointegrated implants exhibited significantly lower mean micromotion (112±176 µm) than non-osseointegrate
  - ▸ 출발(`s41598-021-90142-5`) 세줄: 25편의 생체 내 연구(인간 1, 동물 24)를 체계적으로 검토하여 마이크로모션 크기와 골유착 결과의 관계를 분석함 (PROSPERO CRD42020196686). 골유착된 임플란트의 평균 마이크로모션은 112±176 µm, 비골유착은 349±231 µm로 유의한 차이(p<0.001)이나, 범위가 15–750 µm vs 30–750 µm로 광범위하게 겹쳐 보편적 임계값은 없음. 임상적 함의: 150 µm '금기준'은 오해이며, HA 코팅·나사설계·공극형상(임플란트 요인)과 부하빈도·휴지기간·관찰기

- `s41598-021-90142-5` [implants] (SOFT→brizuela-velasco-2015-insertion-torque-isq-micromobility, 'challenges the' · 도전)
  - **근거 문장**: This systematic review directly challenges the widely cited 150 µm "gold standard" micromotion limit by compiling all quantitative in vivo evidence. It reinforces [[implants/isq/brizuela-velasco-2015-insertion-torque-isq-micromobility]] and [[implants/isq/javed-2013-primary-stability-osseointegration-factors-influence]] by showing micromotion thresholds are context-dependent, not universal.
  - ▸ 출발(`s41598-021-90142-5`) 세줄: 25편의 생체 내 연구(인간 1, 동물 24)를 체계적으로 검토하여 마이크로모션 크기와 골유착 결과의 관계를 분석함 (PROSPERO CRD42020196686). 골유착된 임플란트의 평균 마이크로모션은 112±176 µm, 비골유착은 349±231 µm로 유의한 차이(p<0.001)이나, 범위가 15–750 µm vs 30–750 µm로 광범위하게 겹쳐 보편적 임계값은 없음. 임상적 함의: 150 µm '금기준'은 오해이며, HA 코팅·나사설계·공극형상(임플란트 요인)과 부하빈도·휴지기간·관찰기
  - ▸ 대상(`brizuela-velasco-2015-insertion-torque-isq-micromobility`) 세줄: 체외 연구(n=19, Klockner Essential Cone 임플란트, 소갈비뼈): 같은 시편에서 삽입 토크(IT)·Osstell ISQ·100 N 부하 하 미세운동을 Questar 현미경(2 µm 분해능)으로 동시 측정. 수직 ISQ vs 미세운동: 역 선형(r=0.91, R²=0.82, p<0.0001), 수평 r=0.86; IT vs 미세운동: 역 지수 곡선(R²=0.78), 30–34 N·cm 임계값 미만 급증; IT vs ISQ: 직접 유의 상관(R²=0.73 수직, 0.62 수평).

- `s41598-021-90142-5` [implants] (AMBIG→javed-2013-primary-stability-osseointegration-factors-influence, 'challenges the' · 도전)
  - **근거 문장**: This systematic review directly challenges the widely cited 150 µm "gold standard" micromotion limit by compiling all quantitative in vivo evidence. It reinforces [[implants/isq/brizuela-velasco-2015-insertion-torque-isq-micromobility]] and [[implants/isq/javed-2013-primary-stability-osseointegration-factors-influence]] by showing micromotion thresholds are context-dependent, not universal.
  - ▸ 출발(`s41598-021-90142-5`) 세줄: 25편의 생체 내 연구(인간 1, 동물 24)를 체계적으로 검토하여 마이크로모션 크기와 골유착 결과의 관계를 분석함 (PROSPERO CRD42020196686). 골유착된 임플란트의 평균 마이크로모션은 112±176 µm, 비골유착은 349±231 µm로 유의한 차이(p<0.001)이나, 범위가 15–750 µm vs 30–750 µm로 광범위하게 겹쳐 보편적 임계값은 없음. 임상적 함의: 150 µm '금기준'은 오해이며, HA 코팅·나사설계·공극형상(임플란트 요인)과 부하빈도·휴지기간·관찰기

- `walter-2022-two-types-two-piece-dental-implants` [implants] (SOFT→juan-montesinos-2022-platform-switching-conventional-sr-ma, 'whereas' · 반면(대조))
  - **근거 문장**: - [[implants/mbl/juan-montesinos-2022-platform-switching-conventional-sr-ma]] — SR+MA pooling platform switching against **conventional/matching** platform (MD 0.255 mm less bone loss, p<0.05; PD difference NS). Complementary rather than competing: that meta-analysis pools PS vs non-PS, whereas **both arms here are PS**, so its effect size is not tested or challenged by this paper.
  - ▸ 출발(`walter-2022-two-types-two-piece-dental-implants`) 세줄: 단일센터 무작위대조임상시험(Randomized Controlled Clinical Trial, RCT) 8년 추적(환자 64명, 임플란트 98개; 취리히대학교 스위스) — 고정성 보철(Fixed Restoration)을 지지하는 비매칭(non-matching) 임플란트-abutment 접합부를 가진 두 2피스(two-piece) 시스템 비교: S1 OsseoSpeed TX(Dentsply Sirona) vs S2 Straumann Bone Level SLActive(Straumann AG); 평균
  - ▸ 대상(`juan-montesinos-2022-platform-switching-conventional-sr-ma`) 세줄: SR+MA (9편, 플랫폼 스위칭(PS) 475 vs 일반 462 임플란트, PRISMA, 다중 데이터베이스, 랜덤효과 메타분석): PS vs 일반 플랫폼의 임플란트 주위 결과 비교. PS에서 임플란트 주위 변연골 소실 유의하게 적음 (MD 0.255 mm, p<0.05); 탐침 깊이는 PS에서 0.082 mm 더 증가했으나 비유의 (p>0.05); 1개 연구 제거 민감도 분석에서 탐침 깊이 차이는 유의(MD 0.190 mm). PS의 변연골 보존 이점 확인; 탐침 깊이 결과는 추가 연구 필요; 

- `isler-2025-long-term-treatment-outcomes-peri-implantitis` [implants/peri-implantitis] (HIGH-no-target, 'refut' · 반증)
  - **근거 문장**: - Directly refutes a durable benefit of CGF over collagen membrane: numerically lower success and significantly worse deepest PPD/defect depth with CGF at implant level.
  - ▸ 출발(`isler-2025-long-term-treatment-outcomes-peri-implantitis`) 세줄: 임플란트주위염(Peri-implantitis) 재건수술(이종골 이식 + 익은성장인자(CGF)막 vs 콜라겐막(CM))의 7년 장기 추적 RCT — 원 기록 57명/78개 임플란트 중 34명/49개 임플란트 완료, 전원 임플란트 주위 지지치료(SPIC) 유지 하에서 분석. 치료 성공률은 1년 46.2%/50.0%(CGF/CM군)에서 7년 23.1%/30.8%로 하락, 누적 생존율 81.25% vs 88.8%; 심명 탐침깊이(Deepest PPD, p = 0.040)와 방사선학적 수직결손심도(Vert

- `mercado-2026-surgical-therapy-for-peri-implantitis` [implants/peri-implantitis] (SOFT→holtzman-2026-effect-of-connective-tissue-graft, 'whereas' · 반면(대조))
  - **근거 문장**: - [[implants/peri-implantitis/holtzman-2026-effect-of-connective-tissue-graft]] - randomised CTG + GBR trial, whereas the CTG subgroup here is non-randomised.
  - ▸ 출발(`mercado-2026-surgical-therapy-for-peri-implantitis`) 세줄: 전향적 단일군 코호트(환자 30명, 환자당 임플란트주위염 임플란트 1개, 29명이 10년 완료; 시드니 단일 전문 치주과 의원): 24% EDTA 표면 오염제거 + 콜라겐 10% 함유 탈단백 소 골광물(Deproteinised Bovine Bone Mineral with 10% Collagen, DBBMC) + 법랑기질유도체(Enamel Matrix Derivative, EMD) + 독시사이클린 혼합 이식 후 치관측 전진 피판 봉합, 이후 4-6개월 간격 개별화 지지 임플란트 치료(Supporti
  - ▸ 대상(`holtzman-2026-effect-of-connective-tissue-graft`) 세줄: 이중 기관 무작위대조시험(Randomized Controlled Trial, RCT)(이탈리아 로마·세르비아 베오그라드; 환자 32명, 군당 16명; 12개월 추적, 탈락 없음): 임플란트주위염 수술치료에서 골유도재생술(Guided Bone Regeneration, GBR) + 상피하 결합조직이식(subepithelial Connective Tissue Graft, CTG)(시험군) vs GBR 단독(대조군) 비교, 기저 각화점막(Keratinized Mucosa, KM) <2 mm / ≥2 mm

- `shibli-2026-systemic-and-local-antibiotics-in` [implants/peri-implantitis] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: 국소 항생제도 효과가 있으나 전신 요법보다 덜 효과적으로 보였다; 초록에 효과크기·근거확실성·이상반응·내성 자료가 없고, 전신 우선 결론은 Liu 2026(골 이득 없음) 및 상시 전신 항생제를 경계하는 지침과 상충한다.
  - ▸ 출발(`shibli-2026-systemic-and-local-antibiotics-in`) 세줄: 체계적 문헌고찰 + 쌍대·네트워크 메타분석 (Network Meta-Analysis, NMA; 2026년 3월까지; 21편, 임플란트 1,718개; 무작위효과 모형) — 임플란트주위염 (Peri-implantitis) 외과·비외과 치료에서 기계적 변연청결 (Mechanical Debridement, MD)에 전신·국소 항생제를 추가한 효과를 탐침 깊이 (Probing Pocket Depth, PPD)·임상부착수준 (Clinical Attachment Level, CAL)·탐침 시 출혈 (Bleed

- `jeon-2022-randomized-clinical-trial-evaluate-efficacy` [implants/surface] (HIGH-no-target, 'Contradict' · 반박·충돌)
  - **근거 문장**: - Contradicts the bench-derived notion that a particular optimum Ra (Knabe's 3.43 µm) should drive implant selection.
  - ▸ 출발(`jeon-2022-randomized-clinical-trial-evaluate-efficacy`) 세줄: 무작위 임상시험 (의무기록 검토 분석; 대한구강악안면외과학회지 2022;48:225-231, 분당서울대; 환자 55명, 임플란트 80개 등록·75개 분석): 표면 거칠기 (Roughness, Ra)만 다른 두 SLA 임플란트 — Ra 3.09 µm (Sewon Medics IH2) vs Ra 2.50 µm (Osstem TSIII SA) 비교. 초기 안정성 지수 (Implant Stability Quotient, ISQ) 79.7 vs 82.9, 2차 82.1 vs 84.4; 1년 성공률·생존율 

- `kniha-2023-thermal-osteonecrosis-implant-removal-rat` [implants/osteotomy-thermal] (HIGH-no-target, 'contrary to' · 상반된 결과)
  - **근거 문장**: - **Ca/P ratio**: increased, contrary to osteoporosis pattern (where Ca/P drops) — reflects thermal denaturization pattern
  - ▸ 출발(`kniha-2023-thermal-osteonecrosis-implant-removal-rat`) 세줄: In vivo 쥐 경골 연구 (48마리, 96개 미니나사, 2–4°C·48–50°C 각 1분) — EDX 무기질 조성, TEM 골세포 형태, ISQ (임플란트 안정성 지수, Implant Stability Quotient), 방사선 골높이를 수술 직후·7일에 측정해 열폭발적제거 후보 임계값 탐색. 50°C/1분에서 비가역적 골세포 괴사 (TEM: 공 소강), EDX 칼슘·인산염·나트륨·황 유의 증가(p < 0.01); 냉각 중에서는 2°C가 가장 심한 손상; ISQ 감소·방사선 골소실 증가 경향이

- `seleem-2021-evaluation-oversized-drilling-implant-survival` [implants/osteotomy-thermal] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: - Dropout described as a "split-mouth patient" in a parallel design; MR 6-month CBL 1.3 (text) vs 1.339 (table); 3-month CBL P = .20 contradicts t = 2.55 and a 95% CI of 0.03–0.31.
  - ▸ 출발(`seleem-2021-evaluation-oversized-drilling-implant-survival`) 세줄: 평행군 무작위대조시험 (Randomized Controlled Trial, RCT; NCT03250949): 상악 구치부 치유부위 단일 4.0 mm 테이퍼형 SLA 임플란트 20개 — 제조사 권장 드릴링 (Manufacturer-Recommended, MR) vs 임플란트보다 0.2 mm 넓은 추가 드릴을 3–5 mm 깊이까지만 쓴 치관부 과대형성 드릴링 (Oversized Drilling, OvD), 18개 분석·6개월 추적. MR군은 안정성 저하 (Stability Dip) — 임플란트 안정성

- `einafshar-2024-importance-precision-cortical-bone-drilling` [implants/osteotomy-thermal] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: - Resolved contradictory literature on spindle speed: higher speed consistently raises MT while reducing MTF in this validated model framework.
  - ▸ 출발(`einafshar-2024-importance-precision-cortical-bone-drilling`) 세줄: 소 피질골 시편 + DEFORM-3D V6.02 3D 유한요소해석 (Finite Element Analysis, FEA) 통합 연구: 드릴 초기온도 (Initial Temperature, IT)·직경·끝각 (Point Angle)·스핀들 속도 (225–2700 rpm)·이송속도 (0.5–3 mm/s) 4개 변수가 최대 온도 (Maximum Temperature, MT)·최대 추력 (Maximum Thrust Force, MTF)에 미치는 영향 예측. IT 25 → 5°C 강하 시 MT −26.14

- `paessens-2025-irrigation-bur-size-speed-thermographic-heat-osteotomy` [implants/osteotomy-thermal] (HIGH-no-target, 'refut' · 반증)
  - **근거 문장**: Paeßens 2025 is the first in vitro study to directly measure bone-drill interface temperature during **irrigated** expansion osteotomy via thermographic camera, using cortical bovine bone (3.5 mm thick). Logistic regression over 120 specimens (2.4 mm pilot → 3.2 or 3.8 mm, 200/600/1000 rpm) identified absence of irrigation as the dominant risk factor for critical heat (≥47°C), with OR 177.53 — far
  - ▸ 출발(`paessens-2025-irrigation-bur-size-speed-thermographic-heat-osteotomy`) 세줄: 관개수(생리식염수) 미사용이 임계 골 온도(≥47°C) 발생의 압도적 위험인자(OR 177.53)이며, 저속만으로는 무관개 안전을 보장하지 못함 — 200 rpm 무관개에서도 전 시편 80~100%가 47°C 초과. 200 rpm + 관개 조건에서는 Δ0.8 mm 및 Δ1.4 mm 확장 모두 임계온도 미달(평균 38.08°C, 38.81°C)이어서 단계 축약 프로토콜을 지지. 직접 열화상 계면 측정법을 통해 기존 열전대·파이로미터 연구들이 최대 온도를 구조적으로 과소평가했음을 제시.

- `paessens-2025-irrigation-bur-size-speed-thermographic-heat-osteotomy` [implants/osteotomy-thermal] (HIGH-no-target, 'Refut' · 반증)
  - **근거 문장**: 4. **Refutes low-speed no-irrigation safety**: at 200 rpm without irrigation, 80% of small-step specimens still exceeded 47°C; model predicts W = 0.60 even at 50 rpm without irrigation. Bone harvesting without irrigation is therefore not thermally benign.
  - ▸ 출발(`paessens-2025-irrigation-bur-size-speed-thermographic-heat-osteotomy`) 세줄: 관개수(생리식염수) 미사용이 임계 골 온도(≥47°C) 발생의 압도적 위험인자(OR 177.53)이며, 저속만으로는 무관개 안전을 보장하지 못함 — 200 rpm 무관개에서도 전 시편 80~100%가 47°C 초과. 200 rpm + 관개 조건에서는 Δ0.8 mm 및 Δ1.4 mm 확장 모두 임계온도 미달(평균 38.08°C, 38.81°C)이어서 단계 축약 프로토콜을 지지. 직접 열화상 계면 측정법을 통해 기존 열전대·파이로미터 연구들이 최대 온도를 구조적으로 과소평가했음을 제시.

- `paessens-2025-irrigation-bur-size-speed-thermographic-heat-osteotomy` [implants/osteotomy-thermal] (HIGH-no-target, 'Contradict' · 반박·충돌)
  - **근거 문장**: 5. **Contradicts several prior studies**: Bogovic et al. (inverse speed-temperature correlation), Marzook et al. (inverse, rabbit in vivo), Mihali et al. (inverse step size) — attributing discrepancies to thermocouple/pyrometer limitations in those studies.
  - ▸ 출발(`paessens-2025-irrigation-bur-size-speed-thermographic-heat-osteotomy`) 세줄: 관개수(생리식염수) 미사용이 임계 골 온도(≥47°C) 발생의 압도적 위험인자(OR 177.53)이며, 저속만으로는 무관개 안전을 보장하지 못함 — 200 rpm 무관개에서도 전 시편 80~100%가 47°C 초과. 200 rpm + 관개 조건에서는 Δ0.8 mm 및 Δ1.4 mm 확장 모두 임계온도 미달(평균 38.08°C, 38.81°C)이어서 단계 축약 프로토콜을 지지. 직접 열화상 계면 측정법을 통해 기존 열전대·파이로미터 연구들이 최대 온도를 구조적으로 과소평가했음을 제시.

- `spinato-2022-influence-of-apico-coronal-positioning` [implants/mbl] (SOFT→katafuchi-2018-restoration-contour-is-a-risk, 'unlike' · 다름)
  - **근거 문장**: - [[implants/mbl/cosola-2020-bone-tissue-level-radiological-sr]] and [[implants/mbl/solderer-2025-tissue-level-implant-bone-loss-factors]] — tissue-level vs bone-level MBL context; [[implants/peri-implantitis/katafuchi-2018-restoration-contour-is-a-risk]] (tissue-level implants showed no emergence-angle/contour association with peri-implantitis, unlike bone-level implants).
  - ▸ 출발(`spinato-2022-influence-of-apico-coronal-positioning`) 세줄: 다기관 전향적 관찰연구(STROBE, NCT05363306), 환자 49명·조직수준 임플란트 (Tissue-level implant) 49개(3 mm 기계가공 경점막부, 직경 4.1 mm), 하악 구치부, 수직 점막 두께에 맞춰 식립 깊이를 조절(얇음 <2.5 mm: 경점막부 2 mm 치조정하방 n=18; 중간 2.5–3.5 mm: 1 mm 하방 n=16; 두꺼움 >3.5 mm: 치조정 수준 n=15), 보철물 장착 전 5개월까지 방사선 추적. 5개월 평균 변연골흡수 (T2 ΔPBL)는 얇음·중간
  - ▸ 대상(`katafuchi-2018-restoration-contour-is-a-risk`) 세줄: 단면 방사선학 분석(워싱턴대; 1998–2003 식립 96명/225개, 분석 83명/168개, 평균 추적 10.9년, 맹검 판독) — 보철물 출현각(Emergence Angle, EA)과 볼록/직선/오목 윤곽(Emergence Profile)이 임플란트주위염(Peri-implantitis) 위험 지표인지 평가. 골수준(Bone-level) 임플란트에서 EA >30°군 31.3%(15/48) vs ≤30°군 15.1%(8/53)(차이 16.2%, 95% 신뢰구간(Confidence Interval,

- `spinato-2022-influence-of-apico-coronal-positioning` [implants/mbl] (AMBIG→solderer-2025-tissue-level-implant-bone-loss-factors, 'unlike' · 다름)
  - **근거 문장**: - [[implants/mbl/cosola-2020-bone-tissue-level-radiological-sr]] and [[implants/mbl/solderer-2025-tissue-level-implant-bone-loss-factors]] — tissue-level vs bone-level MBL context; [[implants/peri-implantitis/katafuchi-2018-restoration-contour-is-a-risk]] (tissue-level implants showed no emergence-angle/contour association with peri-implantitis, unlike bone-level implants).
  - ▸ 출발(`spinato-2022-influence-of-apico-coronal-positioning`) 세줄: 다기관 전향적 관찰연구(STROBE, NCT05363306), 환자 49명·조직수준 임플란트 (Tissue-level implant) 49개(3 mm 기계가공 경점막부, 직경 4.1 mm), 하악 구치부, 수직 점막 두께에 맞춰 식립 깊이를 조절(얇음 <2.5 mm: 경점막부 2 mm 치조정하방 n=18; 중간 2.5–3.5 mm: 1 mm 하방 n=16; 두꺼움 >3.5 mm: 치조정 수준 n=15), 보철물 장착 전 5개월까지 방사선 추적. 5개월 평균 변연골흡수 (T2 ΔPBL)는 얇음·중간

- `spinato-2022-influence-of-apico-coronal-positioning` [implants/mbl] (AMBIG→cosola-2020-bone-tissue-level-radiological-sr, 'unlike' · 다름)
  - **근거 문장**: - [[implants/mbl/cosola-2020-bone-tissue-level-radiological-sr]] and [[implants/mbl/solderer-2025-tissue-level-implant-bone-loss-factors]] — tissue-level vs bone-level MBL context; [[implants/peri-implantitis/katafuchi-2018-restoration-contour-is-a-risk]] (tissue-level implants showed no emergence-angle/contour association with peri-implantitis, unlike bone-level implants).
  - ▸ 출발(`spinato-2022-influence-of-apico-coronal-positioning`) 세줄: 다기관 전향적 관찰연구(STROBE, NCT05363306), 환자 49명·조직수준 임플란트 (Tissue-level implant) 49개(3 mm 기계가공 경점막부, 직경 4.1 mm), 하악 구치부, 수직 점막 두께에 맞춰 식립 깊이를 조절(얇음 <2.5 mm: 경점막부 2 mm 치조정하방 n=18; 중간 2.5–3.5 mm: 1 mm 하방 n=16; 두꺼움 >3.5 mm: 치조정 수준 n=15), 보철물 장착 전 5개월까지 방사선 추적. 5개월 평균 변연골흡수 (T2 ΔPBL)는 얇음·중간

- `perezsayans-2022-impact-abutment-geometry-early-marginal` [implants/mbl] (SOFT→seijas-naya-2025-concave-straight-abutment-bone-rct, 'disagree' · 불일치)
  - **근거 문장**: This double-blind randomized trial (Clinical Oral Implants Research 2022;33(10):1038–1048, PMID 35869615, PMC9796139) enrolled 25 patients receiving 4 × 10 mm internal-connection implants in healed posterior sites, with the definitive abutment inserted at surgery and never removed. Eighty implants were randomized to cylindrical (Straight™) or concave (Slim™) abutments; three were lost (two osseoin
  - ▸ 출발(`perezsayans-2022-impact-abutment-geometry-early-marginal`) 세줄: 이중맹검 무작위 대조 임상시험 (Randomized Controlled Trial, RCT) — 환자 25명·임플란트 77개; 일회 지대주 일회 장착 (One-Abutment-One-Time, OAOT) 프로토콜로 오목형 (Concave, Slim) 대 원통형 (Cylindrical, Straight) 지대주를 비교하고 6개월 추적. 6개월 조기 전체 변연골소실 (Marginal Bone Loss, MBL)은 원통형 −0.6 ± 0.7 mm, 오목형 −0.4 ± 0.6 mm(p = 0.030); 
  - ▸ 대상(`seijas-naya-2025-concave-straight-abutment-bone-rct`) 세줄: 이중맹검 무작위대조시험(RCT), 임플란트 68개(21명), IPX 4×10 mm 치조골하 내부육각형 연결, 24개월 추적(스페인). 보철 전 8주 시점에서 오목형(Slim) 아부트먼트군의 평균 변연골소실(MBL)이 유의하게 적었고(−0.18 vs −0.54 mm, p=0.002), 혼합선형회귀 분석에서 오목형 군의 전 기간 MBL이 유의하게 적음 확인(p=0.006–0.026); 오목형 군에서 아부트먼트 높이 증가가 오히려 골소실을 감소시키는 역방향 교호작용 확인(p<0.01). 오목형 아부트먼

- `grandi-2014-one-abutment-one-time-versus` [implants/mbl] (HIGH-far→degidi-2011-one-abutment-at-one-time, 'overturn' · 결론 뒤집음)
  - **근거 문장**: - [[implants/mbl/degidi-2011-one-abutment-at-one-time]] — parallel-batch sibling on the one-abutment-at-one-time protocol, linked in prose for navigation only; no typed edge is set because sibling pages in the same ingest batch are mutually invisible. No `superseded_by`: this older small RCT agrees with held evidence and overturns nothing.
  - ▸ 출발(`grandi-2014-one-abutment-one-time-versus`) 세줄: 다기관 무작위 대조 시험(Randomized Controlled Trial, RCT; 2개 민간 기관, 발치 직전 28명 배정, 전벽 골절 3명 제외 → 영구 어버트먼트군 12명·임시 어버트먼트군 13명) — 즉시 식립 후 즉시 부하(immediate post-extractive loading) 단일 임플란트에서 영구 어버트먼트 비제거와 임시 어버트먼트→맞춤형 어버트먼트 교체를 비교, 부하 후 1년 추적. 12개월 변연골소실(Marginal Bone Loss, MBL): 영구 어버트먼트군 0.11

- `zukauskas-2021-implant-placement-depth-soft-tissue-crestal-stability` [implants/mbl] (HIGH-no-target, 'counterpoint' · 반대 논점)
  - **근거 문장**: - Provides a clinical counterpoint to the wiki's generally positive platform-switching (PS) bone-preservation literature — in this trial the PS arm had the larger reported bone loss.
  - ▸ 출발(`zukauskas-2021-implant-placement-depth-soft-tissue-crestal-stability`) 세줄: 증례대조 임상시험(환자 66명, 2피스 내측 육각 임플란트) — 얇은 연조직에서 하방 식립한 플랫폼 스위칭(Platform Switching, PS) 임플란트와 두꺼운 연조직에서 치조정 상방 식립한 수평 일치 연결 임플란트의 초기 치조정 골 변화 비교. 2개월 평균 골소실은 대조군 0.2 mm(표준편차 0.22 mm, 범위 0.1–1.2 mm) 대 시험군 −0.69 mm(표준편차 0.65 mm, 범위 0–2.6 mm, P<0.05); 1년은 0.28 mm(표준편차 0.36 mm) 대 −0.6 mm

- `zukauskas-2021-implant-placement-depth-soft-tissue-crestal-stability` [implants/mbl] (SOFT→linkevicius-2015-crestal-bone-stability-soft-tissue-thickening-matching, 'whereas' · 반면(대조))
  - **근거 문장**: - [[implants/mbl/linkevicius-2015-crestal-bone-stability-soft-tissue-thickening-matching]] — same research group; isolated soft-tissue thickness at a matching connection and found thick tissue protective, whereas this trial bundles thin tissue with platform switching and subcrestal placement and its thin-tissue arm likewise lost more bone (same direction for thickness). What runs opposite is the e
  - ▸ 출발(`zukauskas-2021-implant-placement-depth-soft-tissue-crestal-stability`) 세줄: 증례대조 임상시험(환자 66명, 2피스 내측 육각 임플란트) — 얇은 연조직에서 하방 식립한 플랫폼 스위칭(Platform Switching, PS) 임플란트와 두꺼운 연조직에서 치조정 상방 식립한 수평 일치 연결 임플란트의 초기 치조정 골 변화 비교. 2개월 평균 골소실은 대조군 0.2 mm(표준편차 0.22 mm, 범위 0.1–1.2 mm) 대 시험군 −0.69 mm(표준편차 0.65 mm, 범위 0–2.6 mm, P<0.05); 1년은 0.28 mm(표준편차 0.36 mm) 대 −0.6 mm
  - ▸ 대상(`linkevicius-2015-crestal-bone-stability-soft-tissue-thickening-matching`) 세줄: 전향적 대조 임상시험(환자 103명, 직경 4.6 mm 내측 육각·수평 일치 연결 임플란트 103개) — 치료하지 않은 얇은 점막, 동종이식막(Allogenic Membrane)으로 두껍게 한 얇은 점막, 선천적으로 두꺼운 점막에서 1년 변연골 소실(MBL, Marginal Bone Loss)을 비교. 1년 골소실: A군(얇은 점막, n=34) 근심 1.65 ± 0.08 mm·원심 1.81 ± 0.06 mm, B군(막으로 두껍게, n=35) 0.31 ± 0.05·0.34 ± 0.05 mm, C군(

- `al-amri-2016-crestal-bone-loss-submerged` [implants/mbl] (HIGH-no-target, 'overturn' · 결론 뒤집음)
  - **근거 문장**: **Supersession check: no.** No page held in this wiki overturns this review's clinical bottom line; the later pooled result reaches the same practical reading. No `superseded_by` is set.
  - ▸ 출발(`al-amri-2016-crestal-bone-loss-submerged`) 세줄: 메타분석 없는 체계적 문헌고찰 (Systematic Review, SR; 총 13편 = 인체 6편 + 동물 7편, 모두 대학병원 시행; 1986년–2015년 10월 검색; 사우디아라비아 킹사우드대학교) — 침습식 (Submerged) vs 비침습식 (Nonsubmerged) 치과 임플란트 주변 치조정골소실 (Crestal Bone Loss, CBL) 평가, 중점질문을 "치조정골 위치 (Crestal) 및 악골내 (Subcrestal) 식립이 치조정골 수준에 영향을 미치는가?"로 설정. 침습식과 비

- `faot-2019-insertion-torque-mandibular-overdenture` [implants/isq] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: G4 (IT ≥45 Ncm) achieved the highest survival rate (95%); G2 and G4 had the higher ISQ values; G3 (IT 30–45 Ncm) had the worst survival (64.3%), producing a paradox contradicting linear torque-stability assumptions.
  - ▸ 출발(`faot-2019-insertion-torque-mandibular-overdenture`) 세줄: 위축성 무치악 하악 환자 31명에게 세경 임플란트(ø2.9mm) 62개를 식립, 삽입 토크(삽입 토크, IT)를 4개 구간(<10, 10–30, 30–45, ≥45 Ncm)으로 분류한 전향적 1년 임상시험. IT ≥45 Ncm(G4) 군에서 생존율 95%였고(임플란트 안정성 지수(Implant Stability Quotient, ISQ)는 G2·G4가 높음), IT 30–45 Ncm(G3) 군은 64.3%로 최저 생존율을 기록해 토크-안정성 선형 관계를 반박하는 G3 역설을 임상 데이터로 처음 확

- `faot-2019-insertion-torque-mandibular-overdenture` [implants/isq] (HIGH-no-target, '반박' · 반박)
  - **근거 문장**: IT ≥45 Ncm(G4) 군에서 생존율 95%였고(임플란트 안정성 지수(Implant Stability Quotient, ISQ)는 G2·G4가 높음), IT 30–45 Ncm(G3) 군은 64.3%로 최저 생존율을 기록해 토크-안정성 선형 관계를 반박하는 G3 역설을 임상 데이터로 처음 확인.
  - ▸ 출발(`faot-2019-insertion-torque-mandibular-overdenture`) 세줄: 위축성 무치악 하악 환자 31명에게 세경 임플란트(ø2.9mm) 62개를 식립, 삽입 토크(삽입 토크, IT)를 4개 구간(<10, 10–30, 30–45, ≥45 Ncm)으로 분류한 전향적 1년 임상시험. IT ≥45 Ncm(G4) 군에서 생존율 95%였고(임플란트 안정성 지수(Implant Stability Quotient, ISQ)는 G2·G4가 높음), IT 30–45 Ncm(G3) 군은 64.3%로 최저 생존율을 기록해 토크-안정성 선형 관계를 반박하는 G3 역설을 임상 데이터로 처음 확

- `ceddia-2025-finite-element-analysis-of-implant` [implants/isq] (HIGH-no-target, 'counter to' · 반대)
  - **근거 문장**: - Demonstrates that ISQ increases slightly with inclination under horizontal load — counter to intuitive concern about instability
  - ▸ 출발(`ceddia-2025-finite-element-analysis-of-implant`) 세줄: Cyroth 임플란트(4 mm×15 mm)를 D2·D3 폴리우레탄 블록에 0°·15°·20° 경사 식립 후, 유한요소분석(FEA) 미세운동→ISQ 방정식 결과를 Osstell RFA 실측치와 비교한 in vitro 연구. FEA ISQ 오차 D3 1.27%, D2 2.86%; 경사 증가 시 ISQ 소폭 상승(D2 60.96→61.10); 피질골 응력 55.4→68.4 MPa(20°), 피크 임플란트 응력 220.2 MPa — 소성변형 한계(130 MPa) 미만. FEA로 다양한 경사 조건 ISQ 

- `naughton-2023-safemount-osstell-transducer-torque-isq` [implants/isq] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: - Demonstrated hand tightening yields significantly lower ISQ than 6 Ncm calibrated torque (p<.001), contradicting Kästel 2019
  - ▸ 출발(`naughton-2023-safemount-osstell-transducer-torque-isq`) 세줄: 체외 폴리우레탄 뼈 블록 연구 (임플란트 7종, 56개, D1–D4 골질): 스마트팩 조임 방법 4종 비교 — 수동, 플라스틱 마운트, SafeMount, 정확한 토크 렌치 6 Ncm. 수동 조임이 정확한 토크 렌치 대비 유의하게 낮은 임플란트 안정성 지수 (Implant Stability Quotient, ISQ) 산출 (계수 −2.05, p<.001); SafeMount와 표준 플라스틱 마운트는 대조군과 유의차 없음. 골밀도가 ISQ 변이의 36%를 차지해 가장 큰 영향 인자였고, 술자는 6%

- `uesugi-2026-investigation-of-the-long-term` [implants/full-arch] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: 6. **Late failures up to 13 yr** — contradicts "early failure only" assumption; mandates lifelong maintenance
  - ▸ 출발(`uesugi-2026-investigation-of-the-long-term`) 세줄: 일본인 203명, 지그+컨벤 923임플란트, all-on-four 즉각부하 3-13년(평균 8.3년 [계산]) 생존 분석. 지그 95.9% vs 컨벤 98.7%(임플란트 레벨 유의차); 구개측 플랫폼 92.5%(HR 18.2), 전신질환 환자 HR 14.9; 실패 9명(11개) 중 6명 상악동염(구개/능선 집중). 구개측 플랫폼 회피가 최우선 예방; 전신질환자 평생 집중 관리; 상악동염 주 실패 모드.

- `szabo-2022-all-on-four-tilted-distal-implants-mbl` [implants/full-arch] (HIGH-no-target, 'in contrast to' · 대조)
  - **근거 문장**: Tilted implants carry a measurable MBL premium vs axial in All-on-Four, in contrast to SRs that found no significant difference; absolute values remain clinically acceptable with good hygiene, but disto-approximal surface of posterior maxillary implants is the highest-risk site.
  - ▸ 출발(`szabo-2022-all-on-four-tilted-distal-implants-mbl`) 세줄: 3.5년 단일기관 회고 연구(36명, 288개 All-on-Four 임플란트); OPT 개별 임플란트 레벨 MBL 측정(기준시점 + 18·30·42개월). 생존율 100%; 경사 원심 임플란트는 전방 축방향 임플란트보다 전 추적 시점에서 MBL 유의하게 큼; 3.5년 상악 0.770 mm, 하악 0.713 mm; 최고 손실 부위 14DA·24DA; 흡연·전신질환이 특정 위치 골소실 악화(P<.05). 경사 임플란트의 MBL 프리미엄이 임상적으로 확인 — 절대치는 허용 범위 내이나 상악 후방 경사 

- `szabo-2022-all-on-four-tilted-distal-implants-mbl` [implants/full-arch] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: Key finding: **tilted implants had significantly greater MBL than axial implants at every time point** — contradicting the pooled SR literature (e.g., Durkan et al. meta-analysis: 0.34–1.14 mm axial vs 0.43–1.13 mm tilted, no significant difference). The reason for the discrepancy is not established by this study. In subgroup analyses, smoking and comorbidities produced significantly higher bone l
  - ▸ 출발(`szabo-2022-all-on-four-tilted-distal-implants-mbl`) 세줄: 3.5년 단일기관 회고 연구(36명, 288개 All-on-Four 임플란트); OPT 개별 임플란트 레벨 MBL 측정(기준시점 + 18·30·42개월). 생존율 100%; 경사 원심 임플란트는 전방 축방향 임플란트보다 전 추적 시점에서 MBL 유의하게 큼; 3.5년 상악 0.770 mm, 하악 0.713 mm; 최고 손실 부위 14DA·24DA; 흡연·전신질환이 특정 위치 골소실 악화(P<.05). 경사 임플란트의 MBL 프리미엄이 임상적으로 확인 — 절대치는 허용 범위 내이나 상악 후방 경사 

- `donos-2026-global-consensus-edentulous-maxilla-group1` [implants/full-arch] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: Working Group 1 of the first Global Consensus for Clinical Guidelines addressed how many implants an edentulous maxilla needs, when to place them, and when to load them. Recommendations were drafted mainly from structured survey results and then labelled against the evidence from three systematic reviews (implant number — Francisco 2026; loading timing — Pannuti 2026; placement timing — Romito 202
  - ▸ 출발(`donos-2026-global-consensus-edentulous-maxilla-group1`) 세줄: 1차 GCCG Working Group 1(105명 중 28명)의 합의 보고서로, AWMF S2k 체계·명목집단기법으로 PRO/ClinRO 체계적 문헌고찰 3편과 전문가(202명 초청, 응답 58%)·환자/타분야 전문가 설문을 근거로 2025년 6월 보스턴 전체회의 투표로 확정. 권고 12개(강한 합의 3, 합의 9; 투표자 61–90명, 평균 83명): 오버덴처·고정성 모두 제시(98%), CBCT(97%), 프리핸드보다 가이드(81%), 고정성은 최소 4개·6개 제안(79%), 오버덴처 최소 

- `donos-2026-global-consensus-edentulous-maxilla-group1` [implants/full-arch] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: - First GCCG-level statement that maxillary overdentures need at least four implants (contradicted only by a satisfaction study on two-implant IODs).
  - ▸ 출발(`donos-2026-global-consensus-edentulous-maxilla-group1`) 세줄: 1차 GCCG Working Group 1(105명 중 28명)의 합의 보고서로, AWMF S2k 체계·명목집단기법으로 PRO/ClinRO 체계적 문헌고찰 3편과 전문가(202명 초청, 응답 58%)·환자/타분야 전문가 설문을 근거로 2025년 6월 보스턴 전체회의 투표로 확정. 권고 12개(강한 합의 3, 합의 9; 투표자 61–90명, 평균 83명): 오버덴처·고정성 모두 제시(98%), CBCT(97%), 프리핸드보다 가이드(81%), 고정성은 최소 4개·6개 제안(79%), 오버덴처 최소 

- `seok-2023-tilted-implants-implant-supported-fixed-hybrid` [implants/full-arch] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: 의도적 경사식립은 지지 임플란트에 해롭지 않았으나, 20° 초과군 19개·다중비교 보정 부재·경사 의존적 2D 계측 때문에 통합 SR+MA와 상충하는 가설생성적 근거로 읽어야 함.
  - ▸ 출발(`seok-2023-tilted-implants-implant-supported-fixed-hybrid`) 세줄: 단일기관 후향적 코호트 (완전 무치악 21명, 임플란트 137개, 2003–2010년 식립, 부하 후 평균 10년 6개월) — 고정 하이브리드 보철 (Fixed Hybrid Prosthesis)을 임플란트 수직 경사도·골이식 여부·오스텔 임플란트 안정성 지수 (Implant Stability Quotient, ISQ)로 분석. 경사도가 커질수록 변연골흡수 (Marginal Bone Loss, MBL)가 감소 (초기 1.21 → 0.87 → 0.33 mm, 최종 2.17 → 1.27 → 0.76 m

- `juboori-2018-using-resonance-frequency-analysis-to` [implants/loading-protocol] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: A six-patient split-mouth pilot compared immediate progressive loading (composite provisional crown out of occlusion at placement, staged to axial contact at 2 months and a PFM crown at 6 months) with submerged delayed loading in the posterior maxilla, tracking ISQ to 6 months. Progressive implants reached ISQ 79 vs 76 at 6 months, but allocation depended on insertion torque (> 30 Ncm to progressi
  - ▸ 출발(`juboori-2018-using-resonance-frequency-analysis-to`) 세줄: 상악 구치부 분할구강 예비 연구, 환자 6명(34–62세), SLA 테이퍼형 임플란트 12개: 한쪽은 식립 즉시 점진적 부하(PL; 식립 당일 교합 없는 복합레진 임시 크라운 → 1개월에 교합면 확대 → 2개월에 축방향 접촉 → 4개월에 임시 크라운 접착 → 6개월에 금속-도재 크라운), 반대쪽은 매몰형 지연 부하(DL, 3개월에 노출); ISQ를 0·1·2·3·6개월에 측정. 식립 시 평균 ISQ는 PL 63, DL 57로 유의한 차이가 있다고 보고되었고, 3개월에 76 대 69, 6개월에 79

- `juboori-2018-using-resonance-frequency-analysis-to` [implants/loading-protocol] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: - Allocation by insertion torque (> 30 Ncm → PL) rather than by random assignment contradicts the randomized description and builds in a higher starting ISQ for PL; DL implants included ISQ values described as low as 20.
  - ▸ 출발(`juboori-2018-using-resonance-frequency-analysis-to`) 세줄: 상악 구치부 분할구강 예비 연구, 환자 6명(34–62세), SLA 테이퍼형 임플란트 12개: 한쪽은 식립 즉시 점진적 부하(PL; 식립 당일 교합 없는 복합레진 임시 크라운 → 1개월에 교합면 확대 → 2개월에 축방향 접촉 → 4개월에 임시 크라운 접착 → 6개월에 금속-도재 크라운), 반대쪽은 매몰형 지연 부하(DL, 3개월에 노출); ISQ를 0·1·2·3·6개월에 측정. 식립 시 평균 ISQ는 PL 63, DL 57로 유의한 차이가 있다고 보고되었고, 3개월에 76 대 69, 6개월에 79

- `kim-2023-clinical-outcome-of-narrow-diameter` [implants/short-narrow] (HIGH-no-target, 'contrary to' · 상반된 결과)
  - **근거 문장**: Implants placed January 2013–December 2018, follow-up data to 2020. Failure = fixture loss or conditions contrary to the success criteria (immobility, radiolucency or bone loss >1.5 mm, persistent pain/paresthesia/discomfort/infection). MBL measured on standardized digital periapical radiographs at placement and 1 year after loading at four sites (ICC >0.9). Kaplan-Meier with log-rank, Cox proport
  - ▸ 출발(`kim-2023-clinical-outcome-of-narrow-diameter`) 세줄: 경희대학교치과병원에서 2013–2018년 식립한 좁은직경 임플란트 (Narrow-Diameter Implant, NDI, ≤3.5 mm) 274개의 후향적 코호트; 최종 보철 후 ≥1년 추적, Kaplan-Meier 생존분석, Cox 모델, 변연골 소실 (Marginal Bone Loss, MBL) 평가. 3년 누적 임플란트 생존율 (survival rate) 92.4% (실패 19개: 초기 골유착 실패 12개, 임플란트주위염 7개); 흡연 (OR=4.758)·골다공증 (OR=3.420)이 유의한

- `ivanyi-2025-fractal-analysis-as-a-predictor` [implants/survival] (HIGH-no-target, '상반된' · 상반)
  - **근거 문장**: 저자는 FD와 간극도 단독으로는 조기 임플란트 실패의 신뢰할 만한 예측 인자가 아니라고 결론지었으나, 이 음성 결과는 검정력이 낮고 본문 결론에 상반된 기대 표현도 섞여 있으므로 프랙탈 분석은 검증되지 않은 보조 지표로만 취급해야 한다.
  - ▸ 출발(`ivanyi-2025-fractal-analysis-as-a-predictor`) 세줄: 헝가리 젬멜바이스 대학교(Semmelweis University)에서 2015-2025년 치료한 환자를 대상으로 한 후향적 증례-대조군 연구: 조기 임플란트 실패 (early implant failure, 보철 부하 전 소실) 환자 24명과 연령·성별을 맞춘 5년 이상 생존 대조군 24명의 하악 골소주 구조를 파노라마 방사선(군당 24명, 3개 부위)에서 프랙탈 차원 (fractal dimension, FD)·간극도 (lacunarity)로, CBCT(군당 15명)에서 3차원 FD로 분석했다. 모

- `ivanyi-2025-fractal-analysis-as-a-predictor` [implants/survival] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: - Source-text issues: Conclusions contradict themselves (not reliable vs valuable tool); lacunarity group order is reversed relative to FD sentences; tables and exact p-values not in the retrieved text; the title was reconstructed from the file stem.
  - ▸ 출발(`ivanyi-2025-fractal-analysis-as-a-predictor`) 세줄: 헝가리 젬멜바이스 대학교(Semmelweis University)에서 2015-2025년 치료한 환자를 대상으로 한 후향적 증례-대조군 연구: 조기 임플란트 실패 (early implant failure, 보철 부하 전 소실) 환자 24명과 연령·성별을 맞춘 5년 이상 생존 대조군 24명의 하악 골소주 구조를 파노라마 방사선(군당 24명, 3개 부위)에서 프랙탈 차원 (fractal dimension, FD)·간극도 (lacunarity)로, CBCT(군당 15명)에서 3차원 FD로 분석했다. 모

- `troiano-2018-early-late-failure-submerged` [implants/survival] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: - **Moustafa Ali et al. 2018** (`moustafa-ali-2018-submerged-vs-nonsubmerged-implant`, *Int J Prosthodont* 2018;31(1):15-22, [10.11607/ijp.5315](https://doi.org/10.11607/ijp.5315)) — **typed edge: `contradicts`** (added in the finalize pass, once both batch siblings had landed). The pair: **bone level converges almost exactly** — Moustafa Ali pools 6 RCTs for MD **0.12 mm** more MBL with submerged
  - ▸ 출발(`troiano-2018-early-late-failure-submerged`) 세줄: 체계적 고찰 + 메타분석 + 시험순차분석(Trial Sequential Analysis, TSA) — PubMed·Scopus·Embase·Web of Science에서 즉시 로딩을 제외하고 매몰형(Submerged) 대 비매몰형(Non-submerged) 치유를 직접 비교한 전향적 무작위·비무작위 대조군 연구 11편. 비매몰형 치유에서 조기 임플란트 실패(Early Implant Failure, EIF)율이 2% 더 높았음. 만기(Late) 실패(식립 6개월 이후)는 두 방식에서 차이가 없었으나

- `da-rocha-coelho-2021-evaluation-of-the-association` [implants/survival] (SOFT→momand-2024-antibiotic-prophylaxis-early-implant-failure, 'whereas' · 반면(대조))
  - **근거 문장**: - [[drug/antibiotics/momand-2024-antibiotic-prophylaxis-early-implant-failure]] — prevention axis: preoperative prophylaxis barely moves EIF, whereas this paper's postoperative-antibiotic signal raises a distinct timing question.
  - ▸ 출발(`da-rocha-coelho-2021-evaluation-of-the-association`) 세줄: 594명 / 임플란트 2,537개의 차트를 후향 검토 — 조기 임플란트 실패(EIF)를 지대주 연결 전까지의 상실로 정의하고 개인·임플란트 두 수준에서 로지스틱회귀 분석(유의수준 5%). EIF는 임플란트 144개(5.68%)·환자 97명(16.3%); 개인 수준 유의인자는 흡연(OR 2.54)·술후 항생제 미사용(OR 2.73)·골증대(OR 1.83), 임플란트 수준에서는 술후 합병증(OR 28.35)·임플란트 길이 ≤8.5 mm(OR 1.79)·직경 <3.75 mm(OR 1.65)가 추가. 나
  - ▸ 대상(`momand-2024-antibiotic-prophylaxis-early-implant-failure`) 세줄: 위약대조 이중맹검 RCT 7편만 포함한 SR+MA(환자 1859명/임플란트 3014개; PROSPERO CRD42021292610): 기존 SR+MA들이 비맹검·고위험-비뚤림 연구를 포함해 상충된 결론을 낸 한계를 방법론적으로 극복. 술전 항생제 예방이 조기 임플란트 실패를 유의하게 줄이지 못함(RR 0.66, 95% CI 0.30–1.47; 위험차 −0.007; NNT 143); GRADE 중간; 즉시 발치 후 임플란트 제외 분석에서 방향 역전(RR 1.10) → 항생제 효과는 발치 후 즉시 식

- `guarnieri-2025-analysis-risk-factors-related-early` [implants/survival] (SOFT→wahlberg-2025-multicenter-early-implant-failures-part-2-patient, 'disagree' · 불일치)
  - **근거 문장**: - [[implants/survival/wahlberg-2025-multicenter-early-implant-failures-part-2-patient]] - smoking not significant for failure (OR 1.61, 0.88-2.94); the two retrospective cohorts disagree on significance.
  - ▸ 출발(`guarnieri-2025-analysis-risk-factors-related-early`) 세줄: 후향적 단일 개인의원 코호트 (이탈리아 트레비소; 환자 392명, 임플란트 930개, 2000-2020): 일반화추정방정식 (Generalized Estimating Equation, GEE)으로 조기 임플란트 실패 (지대주 연결 전 또는 연결 시점)의 환자·수술·임플란트 요인을 분석. 임플란트 단위 조기 실패율 5.8%; 유의 요인 7개 (남성 OR 1.54, 흡연, 방사선·항암치료 이력, 상악 구치부 OR 2.26 [1.32-3.86], 비매몰형 치유 (non-submerged), 임플란트 디
  - ▸ 대상(`wahlberg-2025-multicenter-early-implant-failures-part-2-patient`) 세줄: 후향적 다기관 코호트 (스웨덴 전문센터 3곳; 환자 1,875명, 임플란트 4,670개; 2007·2017 코호트): 환자 단위 다변량 로지스틱 회귀로 1년 이내 조기 실패·합병증 위험인자 분석. 조기 실패는 노출된 임플란트 나사선 (OR 3.47), 환자당 식립 임플란트 수 (임플란트 1개당 OR 1.27), 음식 알레르기 (OR 2.64)와 독립적으로 연관; 흡연은 조기 실패에서 비유의 (OR 1.61, 95% CI 0.88-2.94, p=0.12)였고 조기 합병증에서만 유의 (OR 2.30,

- `shafiee-2025-bruxism-in-implant-supported-rehabilitations` [implants/survival] (HIGH-no-target, 'Contrary to' · 상반된 결과)
  - **근거 문장**: **Bone loss nuance**: Contrary to intuition, systematic reviews (Bertolini, Di Fiore) find insufficient evidence for a causal relationship between bruxism and 임플란트 주위 골 소실 (Peri-implant Bone Loss, PBL). Differences are limited. The primary failure mechanism is mechanical overload — implant body fractures and component failures — not biological peri-implantitis.
  - ▸ 출발(`shafiee-2025-bruxism-in-implant-supported-rehabilitations`) 세줄: 서사 리뷰 (1990–2024): 이갈이(Bruxism) 환자의 임플란트 합병증 및 관리 전략 종합 — 생물학적·기계적·치료적 축 포괄. 이갈이 환자에서 임플란트 실패 위험 2.2–4.7배 증가 (Chrcanovic: 13.0% vs 4.6%, HR 3.396); 교합 스플린트(Occlusal Splint)는 300–900 N 하중에서 응력 33–73% 감소; 연결(Splinted) 보철 설계가 다수 SR에서 생체역학적 우위 확인. 임플란트 주위 골 소실(Peri-implant Bone Loss,

- `kang-2019-early-implant-failure-a-retrospective` [implants/survival] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: - Source-data inconsistencies: 35 failures of 1,031 implants is 3.4%, not the stated 4.4% (95.6% CSR); faculty 11/640 (1.7%) and residents 24/391 (6.1%) do not match the stated 97.5% and 92.6%. The mandible effect is not significant in univariate analysis (p=0.117) and emerges only after adjustment, and the authors themselves say it contradicts a meta-analysis that found maxilla unfavourable. Tabl
  - ▸ 출발(`kang-2019-early-implant-failure-a-retrospective`) 세줄: 단국대학교치과병원에서 2015-2017년 단일 시스템(Luna, Shinhung; 원추형 SLA 골수준 임플란트)으로 식립한 409명의 임플란트 1,031개를 분석한 후향적 단일기관 연구로, 조기 실패 (early failure)는 최종 보철 전 임상적 동요 또는 최종 보철 후 첫 방사선 사진의 임플란트 주위 방사선 투과상으로 정의되었으며 35개(26명)가 실패했다(논문 본문의 조기 생존율은 95.6%). 다변량 Cox 분석에서 수련의 식립 (조정 위험비 [adjusted hazard ratio,

- `masri-2023-the-effect-of-proton-pump` [implants/survival] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: - Text inconsistencies: the Discussion says only anterior mandible contributed significantly in regression, whereas Results and Conclusions report PPI OR 1.91; the Introduction phrases the null hypothesis as PPI use increasing failure; some patient-level percentages are contradictory; tables and many test statistics were stripped from the extraction. ASA 3 having lower failure odds is not explaine
  - ▸ 출발(`masri-2023-the-effect-of-proton-pump`) 세줄: 이스라엘 Rabin Medical Center 단일기관 후향적 코호트 (2011-2019 식립, 환자 687명, 임플란트 2971개; 1년 이상 지속 복용한 양성자펌프억제제 (Proton Pump Inhibitor, PPI) 사용자 환자 119명/임플란트 555개)로, PPI 사용이 보철 부하 후 12개월 이내 제거로 정의한 조기 임플란트 실패 (Early Implant Failure, EIF)의 위험인자인지 평가했다. 임플란트 수준에서 EIF는 PPI 사용자에서 더 흔했고 (5.4% vs 3.5

- `carr-2022-low-insertional-torque-early` [implants/survival] (SOFT→spresser-2025-high-insertional-torque-early, 'whereas' · 반면(대조))
  - **근거 문장**: This retrospective cohort from the Veterans Affairs North Texas Health Care System (Dallas) examined whether insertional torque below 30 N·cm predicts early dental implant failure, using implants placed in 2015–2016 and a time-to-event design censored at 6 months. Across 103 patients and 214 implants, 14 implants (6.5%) failed early — before prosthetic loading — and implants placed at less than 30
  - ▸ 출발(`carr-2022-low-insertional-torque-early`) 세줄: 후향적 코호트 (임플란트 214개, 환자 103명, 미국 VA North Texas 2015–2016; 시간-사건 분석, 추적 6개월 검열): 삽입 토크 (insertional torque, IT) <30 N·cm vs ≥30 N·cm의 조기 실패 비교. 조기 실패 14개 (6.5%); IT <30 N·cm군은 ≥30 N·cm군 대비 조기 실패 위험 약 14배 (hazard ratio 13.909, 95% CI 1.835–105.416, P=0.0108). 저삽입토크 (<30 N·cm)가 조기 실
  - ▸ 대상(`spresser-2025-high-insertional-torque-early`) 세줄: 전향 관찰 연구 (임플란트 207개, 환자 95명, 미국 VA North Texas Dallas): 삽입 토크 (insertional torque, IT) ≥60 N·cm군 vs 30–59 N·cm 대조군, 결과 = 보철 부하 전 조기 실패. 고토크군에서 조기 실패 위험 9배 증가로 통계적 유의 (odds ratio 9.00, 95% CI 1.06–76.18, P=0.043). 고토크는 초기고정을 높일 수 있으나 골흡수·골유착 저해·연조직 소실 위험 — 30–59 N·cm의 안전 중간 구간을 가지

- `grigoras-2024-early-implant-failure-a-meta` [implants/survival] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: The study found *no* significant association with diabetes, cardiovascular disease, or hypertension, and equal maxilla/mandible loss with female predominance — both contradicting the mainstream literature (Manzano: maxilla predominance; male predominance), so it should be read as a dissenting single-operator dataset, not a risk-factor confirmation.
  - ▸ 출발(`grigoras-2024-early-implant-failure-a-meta`) 세줄: 7년 단일 개인병원 후향 코호트(환자 213명·임플란트 810개, 2016–2023, 루마니아 트르구무레슈) — 나이·성별·식립부위·임플란트 종류·전신건강 상태에 따른 보철 전 초기 실패(골유착 실패) 분석. 골유착 실패율 2.71%(22/810), 실패 임플란트의 77.3%(17/22)가 전신질환 환자에서 발생, 실패 최다 길이는 10 mm(40.9%), 성별 간 실패 임플란트 직경 차이 유의(p < 0.001). 당뇨·심혈관질환·고혈압과 유의 연관 **없음**, 상·하악 실패 동일 및 여성 우

- `grigoras-2024-early-implant-failure-a-meta` [implants/survival] (HIGH-no-target, 'contrary to' · 상반된 결과)
  - **근거 문장**: This single-center retrospective observational study followed 213 patients receiving 810 screw-type implants over seven years (2016–2023) in a Romanian private practice, defining failure as non-osseointegration requiring implant removal before final prosthetic loading. The overall early non-osseointegration rate was 2.71% (22/810 implants), and failures clustered in medically compromised patients 
  - ▸ 출발(`grigoras-2024-early-implant-failure-a-meta`) 세줄: 7년 단일 개인병원 후향 코호트(환자 213명·임플란트 810개, 2016–2023, 루마니아 트르구무레슈) — 나이·성별·식립부위·임플란트 종류·전신건강 상태에 따른 보철 전 초기 실패(골유착 실패) 분석. 골유착 실패율 2.71%(22/810), 실패 임플란트의 77.3%(17/22)가 전신질환 환자에서 발생, 실패 최다 길이는 10 mm(40.9%), 성별 간 실패 임플란트 직경 차이 유의(p < 0.001). 당뇨·심혈관질환·고혈압과 유의 연관 **없음**, 상·하악 실패 동일 및 여성 우

- `grigoras-2024-early-implant-failure-a-meta` [implants/survival] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: | Maxilla vs mandible failures | Equal (13 upper / 9 lower by sex breakdowns; contradicts maxilla-dominance) |
  - ▸ 출발(`grigoras-2024-early-implant-failure-a-meta`) 세줄: 7년 단일 개인병원 후향 코호트(환자 213명·임플란트 810개, 2016–2023, 루마니아 트르구무레슈) — 나이·성별·식립부위·임플란트 종류·전신건강 상태에 따른 보철 전 초기 실패(골유착 실패) 분석. 골유착 실패율 2.71%(22/810), 실패 임플란트의 77.3%(17/22)가 전신질환 환자에서 발생, 실패 최다 길이는 10 mm(40.9%), 성별 간 실패 임플란트 직경 차이 유의(p < 0.001). 당뇨·심혈관질환·고혈압과 유의 연관 **없음**, 상·하악 실패 동일 및 여성 우

- `grigoras-2024-early-implant-failure-a-meta` [implants/survival] (SOFT→borba-2017-risk-factors-for-implant-failure, 'disagree' · 불일치)
  - **근거 문장**: - [[implants/survival/borba-2017-risk-factors-for-implant-failure]] — broader risk-factor retrospective; agrees on host susceptibility, disagrees on sex/arch distribution.
  - ▸ 출발(`grigoras-2024-early-implant-failure-a-meta`) 세줄: 7년 단일 개인병원 후향 코호트(환자 213명·임플란트 810개, 2016–2023, 루마니아 트르구무레슈) — 나이·성별·식립부위·임플란트 종류·전신건강 상태에 따른 보철 전 초기 실패(골유착 실패) 분석. 골유착 실패율 2.71%(22/810), 실패 임플란트의 77.3%(17/22)가 전신질환 환자에서 발생, 실패 최다 길이는 10 mm(40.9%), 성별 간 실패 임플란트 직경 차이 유의(p < 0.001). 당뇨·심혈관질환·고혈압과 유의 연관 **없음**, 상·하악 실패 동일 및 여성 우
  - ▸ 대상(`borba-2017-risk-factors-for-implant-failure`) 세줄: 브라질 치과대학에서 대학원생이 지도 하에 식립한 임플란트 774개(202명, 2002–2014)를 GEE로 분석하여 환자 내 군집을 보정했다. 임플란트 생존율 96.8%, 환자 기준 91.8%였으며 25건 실패 중 22건(88%)이 가식보철 전 조기 실패였고, 상악 위치가 다변량 GEE에서 독립 위험인자, 골 증대술은 경계 수준이었다. 흡연자가 13명뿐이어서 흡연 효과를 분석할 수 없었으며, 수련 환경의 특성이 전문가 기관 데이터와의 직접 비교를 제한하지만 조기 실패 우세 패턴은 문헌과 일치한다.

- `sun-2023-effects-of-hyperlipidemia-on-osseointegration` [implants/survival] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: | Hyperlipidemia (retrospective cohort) | Clinical | No influence on implants — contradicts above |
  - ▸ 출발(`sun-2023-effects-of-hyperlipidemia-on-osseointegration`) 세줄: MEDLINE/EMBASE(1985–2023) 기반 서사적 리뷰로 고지혈증이 임플란트 주위 골 생물학에 미치는 기전을 정리하고 골유착 회복을 위한 국소 스타틴 전달 전략을 체계적으로 제안. 고지혈증은 Wnt/β-catenin 억제 및 PPARγ 과활성으로 조골세포 분화를 억제하고 RANKL 경로로 파골세포를 촉진하며 ROS를 증가시켜 골유착을 저해; 임상 2년 추적에서 고콜레스테롤혈증은 임플란트 주위염·실패와 연관(OR = 5.1, P = 0.046). 거친 티타늄 표면 simvastatin 직접

- `nam-2023-the-cumulative-survival-rate-of` [implants/survival] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: - The conclusion says other factors "were significantly associated", contradicting the Results (p>0.05); likely a typo.
  - ▸ 출발(`nam-2023-the-cumulative-survival-rate-of`) 세줄: 후향적 단일 기관 코호트 (서울대학교치과병원 치주과; 환자 151명, Oneplant 마이크로스레드 임플란트 490개, 2006-2010 식립, 2020년 12월까지 10년 초과 추적) — Kaplan-Meier 누적 생존율 (cumulative survival rate, CSR)과 Cox 위험인자 분석. 490개 중 10개 실패 (2.0%), 10년 CSR 97.9%; 다변량 Cox에서 2차 수술 (2-stage surgery)만 유의한 위험인자 (HR 4.769, p=0.039, 95% CI 

- `braga-2005-factors-polymerization-shrinkage-stress` [resin] (HIGH-no-target, 'overturn' · 결론 뒤집음)
  - **근거 문장**: - Should NOT be marked superseded unless a more recent comprehensive SR with higher evidence weight overturns the three-factor framework itself (not merely adds detail to one axis).
  - ▸ 출발(`braga-2005-factors-polymerization-shrinkage-stress`) 세줄: 레진-복합체의 중합수축응력 (Polymerization Shrinkage Stress, PSS)은 부피수축, 겔화 전 점탄성 이완, 와동 구속(C-factor) 세 인자의 복합작용으로 발생한다. 어떤 단일 술식도 모든 재료에서 보편적으로 응력을 줄이지 못하는데, 각 인자에서 재료별 특성이 지배적이기 때문이다. Braga·Ballester·Ferracane의 2005 SR은 다인자 모델의 기준 문헌으로 현재까지 인용된다. ---

- `gauthier-2005-oxygen-inhibition-dental-resins` [resin-bonding] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: 공형광 Raman 분광법으로 점도 증가 → 산소확산 억제 → 표면 중합전환도(DC) 향상 확인; 필러는 산소확산↑/점도↑ 상충 효과; 110°C 이상 → 산소억제층(OIL) 완전 제거.
  - ▸ 출발(`gauthier-2005-oxygen-inhibition-dental-resins`) 세줄: 가우티에 등(2005)은 공형광 Raman 마이크로 분광법으로 광중합 치과 레진의 표면-벌크 간 중합전환도(Degree of Conversion, DC) 기울기를 매핑하고, 점도·필러 함량·중합 온도가 산소 확산을 통해 표면 근방 중합에 어떤 영향을 미치는지 규명했다. 치과 레진의 산소억제층(Oxygen-Inhibited Layer, OIL) 형성 메커니즘에 대한 최초의 엄격한 물리화학적 특성 규명이다. 고점도 레진은 산소 확산 계수를 낮춰 표면 DC를 향상시켰다. 필러는 마이크로 채널을 통한 산

- `gauthier-2005-oxygen-inhibition-dental-resins` [resin-bonding] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: 고점도 레진은 산소 확산 계수를 낮춰 표면 DC를 향상시켰다. 필러는 마이크로 채널을 통한 산소 확산 증가와 전체 점도 증가라는 상충 효과를 일으켰다—순효과는 배합별로 다르다. ~110°C 이상의 중합은 OIL을 완전 제거했다.
  - ▸ 출발(`gauthier-2005-oxygen-inhibition-dental-resins`) 세줄: 가우티에 등(2005)은 공형광 Raman 마이크로 분광법으로 광중합 치과 레진의 표면-벌크 간 중합전환도(Degree of Conversion, DC) 기울기를 매핑하고, 점도·필러 함량·중합 온도가 산소 확산을 통해 표면 근방 중합에 어떤 영향을 미치는지 규명했다. 치과 레진의 산소억제층(Oxygen-Inhibited Layer, OIL) 형성 메커니즘에 대한 최초의 엄격한 물리화학적 특성 규명이다. 고점도 레진은 산소 확산 계수를 낮춰 표면 DC를 향상시켰다. 필러는 마이크로 채널을 통한 산

- `heintze-2010-clinical-performance-cervical-restorations-ma` [resin-bonding] (SOFT→mahn-2015-bonding-parameters-cervical-restorations-ma, 'whereas' · 반면(대조))
  - **근거 문장**: - [[resin-bonding/mahn-2015-bonding-parameters-cervical-restorations-ma]] — later, larger update from the same group (81 trials); agrees that enamel beveling has no effect and roughening helps, but associates rubber dam combined with roughened dentin with higher retention, whereas this 2010 analysis found no isolation effect; the two analyses overlap in source trials, so they are not independent c
  - ▸ 출발(`heintze-2010-clinical-performance-cervical-restorations-ma`) 세줄: 관찰기간 18개월 이상의 치경부 수복물 전향적 임상연구를 대상으로 한 메타분석 (Meta-Analysis): 복합레진 및 글라스아이오노머 계열 수복물, 임상연구 50편·접착 시스템 40종, 연구 효과와 실험 효과를 포함한 선형 혼합모형으로 분석. 3년 시점 평균 10%가 탈락 (유지 소실), 24%가 변연 변색을 보였고 (범위: 탈락 0-50%, 변색 0-74%) 이차우식은 거의 없었다; 2단계 자가산부식 접착제 (Two-step Self-etch Adhesive)가 가장 좋고 1단계 자가산부식 
  - ▸ 대상(`mahn-2015-bonding-parameters-cervical-restorations-ma`) 세줄: 전향적 임상시험 기반 체계적 문헌고찰 및 메타분석 (Systematic Review and Meta-Analysis): 관찰기간 18개월 이상의 5급 (Class V) 치경부 수복물 전향적 임상시험 81편·185개 실험·접착제 47종 (복합레진, 글라스아이오노머 시멘트 (Glass-Ionomer Cement, GIC), 레진강화형 글라스아이오노머 (Resin-Modified Glass Ionomer Cement, RMGIC), 폴리애시드 변형 레진 복합체 (Polyacid-Modified Resi

- `hamdi-2025-surface-pretreatments-sclerotic-dentin-bond-sr` [resin-bonding] (HIGH-no-target, 'conflicting result' · 상충 결과)
  - **근거 문장**: **Inconsistency**: studies reported conflicting results even within the same pretreatment category.
  - ▸ 출발(`hamdi-2025-surface-pretreatments-sclerotic-dentin-bond-sr`) 세줄: SR (8편, in vitro): NCCL 경화상아질 전처리 — EDTA·NaOCl 효과 없거나 열등; 37% 인산 연장(15–90초) ± 샌드블라스팅 잠재적 향상. 증거 수준 낮음, 대부분 높은 비뚤림 위험 — 가이드라인 수립 불충분. 현재 최선 권고: NCCL 경화상아질 → 37% 인산 연장 적용 ± 기계적 거칠기 부여 후 복합레진 접착. ---

- `shimizu-2021-evaluation-of-restorative-techniques-for` [resin-bonding] (SOFT→kikuta-2025-fillers-4-meta-mma-tbb-resin-root-caries, 'whereas' · 반면(대조))
  - **근거 문장**: - [[resin-bonding/kikuta-2025-fillers-4-meta-mma-tbb-resin-root-caries]] — same Super-Bond material axis in vitro; Kikuta modifies the 4-META/MMA-TBB resin with fillers, whereas Shimizu replaces it with a composite-based system (prose only: different clinical indication, no direct comparison).
  - ▸ 출발(`shimizu-2021-evaluation-of-restorative-techniques-for`) 세줄: 체외 (In-vitro) 실험 연구 (소 하악 절치 80개로 만든 300 um 파절 간극 모델, 5군 군당 n=16, 70 N 50,000회 주기부하로 저작 1개월 모사) — 4-META/MMA-TBB 레진 (Super-Bond) 대조군과 화학중합형 본딩제 + 청색 코어용 복합레진 (UB + ESTECORE) 조합 4종의 상아질 표면처리를 수직치근파절 (Vertical Root Fracture, VRF) 수복용으로 비교. EC-G군 (10% 구연산·3% 염화제2철 용액 "10-3" + UB + E
  - ▸ 대상(`kikuta-2025-fillers-4-meta-mma-tbb-resin-root-caries`) 세줄: 인 비트로 연구(DSC 경화시간 + ISO-4049 굴곡강도 + 근면 상아질 전단접착·열순환 10,000회; n=3~15/군) — 4-META/MMA-TBB(슈퍼본드) 수지에 3 wt% filler 3종(유기복합 OC·45S5 생활성유리 BG·알루미노실리케이트 AS) 첨가 후 비교. 유기복합 filler(OC)는 경화시간을 유의하게 단축하고 굴곡강도는 상용제(Bondfill SB Plus)보다 낮았고(multi 색상만 유의차 없음), 열순환 후 근면 상아질 전단접착강도는 다른 군보다 유의하게 높음

- `visconti-2026-antibiotic-prophylaxis-dental-implant-augmentation` [drug] (HIGH-no-target, 'conflicting finding' · 상충 결과)
  - **근거 문장**: As of the protocol stage, no results are available. One pre-existing RCT found no benefit from systemic antibiotics in healthy patients with simultaneous GBR, while conflicting findings exist in the broader literature. The companion Cochrane review for implants without augmentation (Esposito 2013) provides context for interpreting future results from this protocol.
  - ▸ 출발(`visconti-2026-antibiotic-prophylaxis-dental-implant-augmentation`) 세줄: 비스콘티 등(2026)은 골증대술(Guided Bone Regeneration, GBR 또는 상악동 거상) 동반 임플란트 식립 시 전신 예방적 항생제(Prophylactic Antibiotic) 투여 대 비투여를 평가하는 코크란 프로토콜(CD016385)을 등록했다. 기존 항생제 예방 근거가 주로 골증대술 비시행 사례에서 비롯됐다는 갭을 겨냥한다. 분석 단위를 임플란트가 아닌 참여자로 설정해 단위 분석 오류를 방지한다. 흡수성·비흡수성 차폐막 별, 수평·수직 GBR 별 하위군 분석이 계획됐다. 현

- `visconti-2026-antibiotic-prophylaxis-dental-implant-augmentation` [drug] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: 현재 프로토콜 단계로 결과는 없다. 기존 1건의 RCT가 건강한 환자의 동시 GBR에서 전신 항생제 편익이 없음을 보고했으나 문헌 전체에 상충되는 결과가 존재한다. 비골증대술 임플란트 항생제 예방 코크란 리뷰(에스포시토 2013)가 향후 결과 해석의 맥락을 제공한다.
  - ▸ 출발(`visconti-2026-antibiotic-prophylaxis-dental-implant-augmentation`) 세줄: 비스콘티 등(2026)은 골증대술(Guided Bone Regeneration, GBR 또는 상악동 거상) 동반 임플란트 식립 시 전신 예방적 항생제(Prophylactic Antibiotic) 투여 대 비투여를 평가하는 코크란 프로토콜(CD016385)을 등록했다. 기존 항생제 예방 근거가 주로 골증대술 비시행 사례에서 비롯됐다는 갭을 겨냥한다. 분석 단위를 임플란트가 아닌 참여자로 설정해 단위 분석 오류를 방지한다. 흡수성·비흡수성 차폐막 별, 수평·수직 GBR 별 하위군 분석이 계획됐다. 현

- `seki-2020-antihypertensive-medications-clinical-parameters-anodized` [drug/systemic-disease] (HIGH-no-target, 'counterpoint' · 반대 논점)
  - **근거 문장**: This Japanese retrospective cohort (Nihon University, 2003–2018) examined peri-implant tissue health in 35 patients (77 TiUnite anodized implants) over a mean follow-up of 7 years. Despite zero implant loss in both groups, antihypertensive medication users had significantly higher peri-implantitis rates (26.5% vs 4.7%, OR 7.38) and greater probing pocket depth. Multivariate logistic regression ide
  - ▸ 출발(`seki-2020-antihypertensive-medications-clinical-parameters-anodized`) 세줄: 후향코호트(TiUnite 양극산화 임플란트 77개/35환자, 평균 84.8개월, 일본대학); 항고혈압약(CCB·ARB·치아자이드) 복용 13환자/34임플란트 vs 정상혈압 22환자/43임플란트; 치주임플란트염(Peri-implantitis) = PPD ≥6 mm + BoP/화농 + 골소실 ≥25%; 로지스틱 회귀분석. 치주임플란트염 임플란트 수준 26.5% vs 4.7%(OR 7.38; 다변량 OR 12.90), 평균 PPD 3.8 vs 3.0 mm; 양군 모두 7년간 임플란트 손실 없음. 항고혈

- `montebugnoli-1999-vasovagal-syncope-heart-transplant-dental` [drug/systemic-disease] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: Montebugnoli and Montanari (Oral Surg Oral Med Oral Pathol Oral Radiol Endod 1999;87(6):666-9) report 3 episodes of vasovagal syncope in 3 heart transplant recipients undergoing periodontal surgery. The paper is set up as a test of mechanism: the pathogenesis of vasovagal syncope during emotional stress is contested, and one prominent account places the trigger in cardiac C-fiber mechanoreceptors 
  - ▸ 출발(`montebugnoli-1999-vasovagal-syncope-heart-transplant-dental`) 세줄: 심장이식 (Heart Transplant) 환자 3명에서 치주 수술 중 발생한 미주신경성 실신 (Vasovagal Syncope, VVS) 3례 보고 (이탈리아 볼로냐; 초록 전용) — 이식된 공여 심장은 미주신경·교감신경 지배가 완전히 없다는 전제를 이용한 자연실험 (Natural Experiment)에 해당한다. 모든 삽화에서 수축기혈압 (Systolic Blood Pressure, SBP)이 137 ± 5 mmHg에서 76 ± 3.6 mmHg로 하강했으나, 심박수 (Heart Rate, HR

- `montebugnoli-1999-vasovagal-syncope-heart-transplant-dental` [drug/systemic-disease] (SOFT→arakeri-2010-trigeminocardiac-reflex-hypothesis-syncope-extraction, 'whereas' · 반면(대조))
  - **근거 문장**: - [[drug/systemic-disease/arakeri-2010-trigeminocardiac-reflex-hypothesis-syncope-extraction]] — complementary mechanistic axis: Arakeri locates the trigger in trigeminal afferents (CN V2/V3), whereas this report probes the efferent side; both can be true simultaneously.
  - ▸ 출발(`montebugnoli-1999-vasovagal-syncope-heart-transplant-dental`) 세줄: 심장이식 (Heart Transplant) 환자 3명에서 치주 수술 중 발생한 미주신경성 실신 (Vasovagal Syncope, VVS) 3례 보고 (이탈리아 볼로냐; 초록 전용) — 이식된 공여 심장은 미주신경·교감신경 지배가 완전히 없다는 전제를 이용한 자연실험 (Natural Experiment)에 해당한다. 모든 삽화에서 수축기혈압 (Systolic Blood Pressure, SBP)이 137 ± 5 mmHg에서 76 ± 3.6 mmHg로 하강했으나, 심박수 (Heart Rate, HR
  - ▸ 대상(`arakeri-2010-trigeminocardiac-reflex-hypothesis-syncope-extraction`) 세줄: 가설 논문 (Hypothesis Paper, Med Hypotheses 2010; 초록 전용으로 전문 미확보) — 상악 제1대구치 발치 후 삼차신경-심장 반사 (Trigeminocardiac Reflex, TCR) 1례를 보고하고, 이어 국소마취 하 발치 400건을 관찰했다고 서술한다. 가설의 핵심은 교감신경 반사가 차단된 전신마취 상황에서 주로 알려진 TCR이 국소마취 하 상악 대구치 발치에서도 일어나(저자 명명 치성-심장 반사 (Dento-cardiac Reflex)) 실신을 매개한다는 것이며

- `momand-2024-antibiotic-prophylaxis-early-implant-failure` [drug/antibiotics] (HIGH-far→uesugi-2024-risk-factors-early-failure-all-on-four, '대비되는' · 대비)
  - **근거 문장**: 조기 임플란트 실패 surveillance 배치에서 "예방 가능한가?"라는 개입 측 질문을 담당하는 최신 SR+MA. 위험인자 코호트인 [[implants/yari-2023-risk-factors-early-implant-failure]]·[[implants/uesugi-2024-risk-factors-early-failure-all-on-four]]가 흡연·해부·로딩을 강조하는 반면, 본 연구는 항생제 예방이 조기 실패를 거의 줄이지 못함(NNT 143)을 보여 개입 우선순위를 재정렬한다. 기존 [[drug/antibiotics/torof-2023-antibiotic-dental-implant-procedures-sr-ma]](항생제군 실패 RR 0.31, 단 일상적 투여는 권하지 않음)와 대비되는 결과 
  - ▸ 출발(`momand-2024-antibiotic-prophylaxis-early-implant-failure`) 세줄: 위약대조 이중맹검 RCT 7편만 포함한 SR+MA(환자 1859명/임플란트 3014개; PROSPERO CRD42021292610): 기존 SR+MA들이 비맹검·고위험-비뚤림 연구를 포함해 상충된 결론을 낸 한계를 방법론적으로 극복. 술전 항생제 예방이 조기 임플란트 실패를 유의하게 줄이지 못함(RR 0.66, 95% CI 0.30–1.47; 위험차 −0.007; NNT 143); GRADE 중간; 즉시 발치 후 임플란트 제외 분석에서 방향 역전(RR 1.10) → 항생제 효과는 발치 후 즉시 식

- `teoh-2021-oral-antibiotic-empirical-acute-dentoalveolar-infections` [drug/antibiotics] (HIGH-no-target, '상반되' · 상반)
  - **근거 문장**: - 무항생제와 비교한 무작위 연구 2편을 제시: 결과는 상반되나 두 연구 모두 무항생제군의 악화는 없었음.
  - ▸ 출발(`teoh-2021-oral-antibiotic-empirical-acute-dentoalveolar-infections`) 세줄: 체계적 문헌고찰(2,994편 → 8편 포함): 급성 치성감염(농양)에 사용된 amoxicillin·amox-clav·cefalexin·clindamycin·metronidazole 등 다양한 경구 항생제 요법 평가. 채택된 거의 모든 요법이 임상 성공했으며, 무항생제와 비교한 무작위 연구 2편은 상반됨(1편 차이 없음, 1편은 항생제군 증상이 약 2일 짧음); 광범위 1차 경험적 처방을 정당화할 근거 없음. 배농·감염원 제거(근관치료·발치·절개)가 성공의 1차 요인; 건강 환자에서 좁은 스펙트럼 

- `zingel-2025-nsaids-cardiovascular-risk-inflammatory-arthritis` [drug/analgesics] (HIGH-no-target, 'In contrast to' · 대조)
  - **근거 문장**: In contrast to the general population, most data reviewed do not show increased cardiovascular risk with NSAIDs in RA/AS patients, and NSAIDs may be cardioprotective by reducing the elevated systemic inflammatory burden inherent to these diseases; a few studies do report a small increase (e.g. RR 1.18, 95% CI 1.01–1.38), driven mainly by rofecoxib.
  - ▸ 출발(`zingel-2025-nsaids-cardiovascular-risk-inflammatory-arthritis`) 세줄: 서술적 고찰 (Atherosclerosis Plus 2026;64:1–8): 오슬로 RA 레지스트리 등 관찰 데이터로 염증성 관절염(RA·AS) 환자에서 NSAIDs의 심혈관 위험 검토. 일반 인구와 달리 RA·AS 환자에서는 검토된 자료 대부분에서 NSAIDs의 심혈관 위험 증가가 뚜렷하지 않고 전신 염증 억제를 통한 심보호 가능성도 제시되나, 일부 연구는 소폭 증가(RR 1.18, 주로 rofecoxib)를 보고함. 치과 처방 실무에서 RA·AS 환자에게 술후 통증 관리를 위한 NSAID 처방

- `miroshnychenko-2023-analgesics-acute-dental-pain` [drug/analgesics] (SOFT→di-spirito-2022-endodontic-pain-management-overview, 'unlike' · 다름)
  - **근거 문장**: - [[drug/analgesics/di-spirito-2022-endodontic-pain-management-overview]] — endodontic pain pharmacologic management overview; complementary adult context where pulpitis pain IS covered, unlike this pediatric review's extraction-only evidence.
  - ▸ 출발(`miroshnychenko-2023-analgesics-acute-dental-pain`) 세줄: - 소아(≤ 12세) 발치 후 급성 치통의 경구 진통제에 관한 체계적 문헌고찰 및 메타분석 (Systematic Review and Meta-Analysis, SRMA): 무작위대조시험 (Randomized Controlled Trial, RCT) 6편(연구당 45–201명, 평균 연령 5.5–9.3세), 2022년 ADA(미국치과협회) 소아 급성 치통 임상지침의 근거. - 이부프로펜과 아세트아미노펜은 위약보다 낫지만 서로 간 차이는 사소했고, 이부프로펜(5 mg/kg)+아세트아미노펜(15 mg/
  - ▸ 대상(`di-spirito-2022-endodontic-pain-management-overview`) 세줄: 체계적 고찰 개요(Healthcare 2022)와 기술적 요인 서술 고찰 통합: 근관 술후통증(환자의 2.5–60%, 6–12시간 최고조) 약물·비약물 관리 포괄. NSAIDs(ibuprofen ± APAP) 1차 약물치료; 코르티코스테로이드(dexamethasone)는 NSAID 보조제로 추가 이득; 술전 예방투여가 술후 반응투여보다 우월. 기구의 근첨 외 이탈·세정액 농도/용량·단일 vs 다회 방문 등 기술적 요인도 통증에 영향; 진통 목적 항생제 사용은 근거 없음.

- `etikala-2019-nsaids-periodontal-implant-therapy-review` [drug/analgesics] (HIGH-no-target, 'conflicting result' · 상충 결과)
  - **근거 문장**: NSAIDs produce conflicting results for periodontal wound healing (no clear conclusion); selective COX-2 inhibitors could inhibit bone formation around orthopedic implants; human clinical evidence is of poor quality and animal results conflict.
  - ▸ 출발(`etikala-2019-nsaids-periodontal-implant-therapy-review`) 세줄: 서술적 고찰(Compend 2019; 치주 임상연구 9편 + 동물연구 4편 + 임플란트 인체 임상연구 2편): NSAIDs가 치주 창상 치유 및 임플란트 골유착(Osseointegration)에 미치는 영향 검토. 치주 창상 치유에 대한 NSAIDs 결과 상충(명확한 결론 없음); 선택적 COX-2 억제제는 정형외과 임플란트 주위 골형성을 억제할 수 있음; 인체 근거는 질이 낮고 동물 결과도 상충. 임플란트 시술 후 NSAID 처방 시 골유착 영향 인지 필요; 저자들은 특정 대체약이나 투여 기간을

- `etikala-2019-nsaids-periodontal-implant-therapy-review` [drug/analgesics] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: 치주 창상 치유에 대한 NSAIDs 결과 상충(명확한 결론 없음); 선택적 COX-2 억제제는 정형외과 임플란트 주위 골형성을 억제할 수 있음; 인체 근거는 질이 낮고 동물 결과도 상충.
  - ▸ 출발(`etikala-2019-nsaids-periodontal-implant-therapy-review`) 세줄: 서술적 고찰(Compend 2019; 치주 임상연구 9편 + 동물연구 4편 + 임플란트 인체 임상연구 2편): NSAIDs가 치주 창상 치유 및 임플란트 골유착(Osseointegration)에 미치는 영향 검토. 치주 창상 치유에 대한 NSAIDs 결과 상충(명확한 결론 없음); 선택적 COX-2 억제제는 정형외과 임플란트 주위 골형성을 억제할 수 있음; 인체 근거는 질이 낮고 동물 결과도 상충. 임플란트 시술 후 NSAID 처방 시 골유착 영향 인지 필요; 저자들은 특정 대체약이나 투여 기간을

- `etikala-2019-nsaids-periodontal-implant-therapy-review` [drug/analgesics] (HIGH-no-target, 'conflicting result' · 상충 결과)
  - **근거 문장**: Narrative literature review addressing two clinical questions: (1) how do NSAIDs affect periodontal wound healing? (2) do NSAIDs affect osseointegration of dental implants? 9 clinical studies on periodontal healing showed conflicting results — no clear conclusion. For dental implant osseointegration, 4 animal studies and 2 human clinical studies were reviewed; selective COX-2 inhibitors could inhi
  - ▸ 출발(`etikala-2019-nsaids-periodontal-implant-therapy-review`) 세줄: 서술적 고찰(Compend 2019; 치주 임상연구 9편 + 동물연구 4편 + 임플란트 인체 임상연구 2편): NSAIDs가 치주 창상 치유 및 임플란트 골유착(Osseointegration)에 미치는 영향 검토. 치주 창상 치유에 대한 NSAIDs 결과 상충(명확한 결론 없음); 선택적 COX-2 억제제는 정형외과 임플란트 주위 골형성을 억제할 수 있음; 인체 근거는 질이 낮고 동물 결과도 상충. 임플란트 시술 후 NSAID 처방 시 골유착 영향 인지 필요; 저자들은 특정 대체약이나 투여 기간을

- `etikala-2019-nsaids-periodontal-implant-therapy-review` [drug/analgesics] (HIGH-no-target, 'Conflicting result' · 상충 결과)
  - **근거 문장**: | Implant osseointegration (animal) | 4 studies | Conflicting results |
  - ▸ 출발(`etikala-2019-nsaids-periodontal-implant-therapy-review`) 세줄: 서술적 고찰(Compend 2019; 치주 임상연구 9편 + 동물연구 4편 + 임플란트 인체 임상연구 2편): NSAIDs가 치주 창상 치유 및 임플란트 골유착(Osseointegration)에 미치는 영향 검토. 치주 창상 치유에 대한 NSAIDs 결과 상충(명확한 결론 없음); 선택적 COX-2 억제제는 정형외과 임플란트 주위 골형성을 억제할 수 있음; 인체 근거는 질이 낮고 동물 결과도 상충. 임플란트 시술 후 NSAID 처방 시 골유착 영향 인지 필요; 저자들은 특정 대체약이나 투여 기간을

- `kim-2026-dental-complications-antithrombotic-korean-cohort` [drug/anticoagulants] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: Bridged patients and grafted implant sites deserve more haemostatic planning, but the estimates are unstable (41 events) and the paper contradicts itself on implant placement alone and on single antiplatelet therapy.
  - ▸ 출발(`kim-2026-dental-complications-antithrombotic-korean-cohort`) 세줄: 줄1: 한국 2개 자료의 후향적 연구 (2015–2019, 심혈관질환 진단 30세 이상): 단일 치과병원 (n=1,878)은 술후 출혈, 국민건강보험 표본코호트 (치과치료 714,397건)는 30일 전신 합병증을 평가. 줄2: 술후 출혈 2.18% (41/1,878); 비타민 K 길항제 (Vitamin K Antagonist, VKA) + 헤파린 브리징 (Heparin Bridging) 오즈비 (Odds Ratio, OR) 9.837 (95% CI 1.276–15.062), 골이식 동반 임플란트 

- `cotrim-2015-accidental-ingestion-of-dentistry-material` [drug/medical-emergencies] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: 작거나 박힌 금속 이물은 단순 X선이 음성이거나 상충할 수 있으며, 인용 수치는 이물의 75% 자연 통과, 치과 기인 이물 3.6–27.7%, 통상 7–10일 배출.
  - ▸ 출발(`cotrim-2015-accidental-ingestion-of-dentistry-material`) 세줄: 청소년 3례: 17세 여자가 수면 중 교정 브라켓 삼킴 (X선 음성, 내시경에서 위 전정부 점막에 박힌 3×4 mm 브라켓을 그물로 제거), 13세가 치과 시술 중 4 cm 근관 파일 삼킴 (CT로 원위 십이지장/근위 공장 정체 확인, 풍선 소장내시경으로 제거), 15세가 1.5 cm 수술용 칼날 삼킴 (4일째까지 자연 배출). 작거나 박힌 금속 이물은 단순 X선이 음성이거나 상충할 수 있으며, 인용 수치는 이물의 75% 자연 통과, 치과 기인 이물 3.6–27.7%, 통상 7–10일 배출. 임상

- `cotrim-2015-accidental-ingestion-of-dentistry-material` [drug/medical-emergencies] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: 청소년 3례(브라켓, 근관 파일, 수술용 칼날)로 영상이 음성이거나 상충할 때의 진단 난점과 내시경 접근 한계를 보여 준다. 성인 중심 자료 (Huh 2022, Tagliaferri 2022)에 소아·교정 맥락을 보태며, 3례 모두 예방 가능했다는 저자 판단을 담는다.
  - ▸ 출발(`cotrim-2015-accidental-ingestion-of-dentistry-material`) 세줄: 청소년 3례: 17세 여자가 수면 중 교정 브라켓 삼킴 (X선 음성, 내시경에서 위 전정부 점막에 박힌 3×4 mm 브라켓을 그물로 제거), 13세가 치과 시술 중 4 cm 근관 파일 삼킴 (CT로 원위 십이지장/근위 공장 정체 확인, 풍선 소장내시경으로 제거), 15세가 1.5 cm 수술용 칼날 삼킴 (4일째까지 자연 배출). 작거나 박힌 금속 이물은 단순 X선이 음성이거나 상충할 수 있으며, 인용 수치는 이물의 75% 자연 통과, 치과 기인 이물 3.6–27.7%, 통상 7–10일 배출. 임상

- `umesan-2012-prevention-and-management-of-accidental` [drug/medical-emergencies] (HIGH-no-target, '상충' · 상충)
  - **근거 문장**: 임상적으로 러버댐이 어려운 교정 진료의 예방 수칙을 보태지만 결과 자료가 없고, 누운 환자는 덜 삼킨다는 한 제안은 일반적인 자세 권고와 상충.
  - ▸ 출발(`umesan-2012-prevention-and-management-of-accidental`) 세줄: 교정 장치·부품의 우발적 삼킴·흡인 예방과 관리를 다룬 서술형 리뷰 (관리 순서도 포함); 저자들은 실제 발생률이 불명확하고 과소 보고된다고 기술. 인용 수치: 치과 기원은 삼킨 이물의 3.6–27.7%, 소화관 천공 1% 미만, 흡인 이물의 자발적 배출 1–2%, 흡인 합병증 약 6%, 장 통과 2–12일; 예방은 밴드·가철성 장치 치실 결찰, 아치와이어 고정 (cinch), 마지막 구치 튜브 뒤 아치와이어 5 mm 이하, 고용량 흡인, 거즈 스크린, 방사선 불투과성 아크릴. 임상적으로 러버댐이

- `garcaguerrero-2021-vertical-root-fractures-a-time` [cracked-tooth] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: Caveats: the "16.42% prevalence" is not estimable from a 1:3 matched case-control sample; the Abstract's "retreatment ... five to ten years" disagrees with the Results (largest effect at 1–5 years); the Group 2 narrative states a 12% reduction in fracture probability for retreated teeth, contradicting the positive OR. Calcium hydroxide causation rests on cited in vitro work, not on this study.
  - ▸ 출발(`garcaguerrero-2021-vertical-root-fractures-a-time`) 세줄: 중첩 환자-대조군 연구 (Nested case-control; STROBE; 콜롬비아 2개 대학 근관치료 대학원 클리닉; 수술로 확인된 수직치근파절 (Vertical Root Fracture, VRF) 90례 vs 시간 매칭 대조 270개, 근관치료치) — 치료 후 3개 시간대 (1–5년, 6–10년, 11–17년)별 임상 위험요인 분석. 재근관치료 (Retreatment)는 초회 치료 대비 1–5년 구간 (OR 12.19, 95% CI 3.64–40.81)과 6–10년 구간 (OR 4.28, 9

- `al-moraissi-2021-hierarchy-different-treatments-myogenous-temporomandibular` [tmj] (HIGH-far→zhang-2026-nonpharmacological-myogenic-tmd-nma, 'contradict' · 반박·충돌)
  - **근거 문장**: [[tmj/zhang-2026-nonpharmacological-myogenic-tmd-nma]] (41 RCTs, search to Oct 2025, nonpharmacological only) ranks photobiomodulation first for pain (SUCRA 88.9%), manual therapy second (79.9%), and finds occlusal splint and exercise not significant versus conventional care. This 2021 NMA differs in three ways: it includes injections, BTX-A, ozone and hypnosis; its search ended in 2018, before mu
  - ▸ 출발(`al-moraissi-2021-hierarchy-different-treatments-myogenous-temporomandibular`) 세줄: 체계적 문헌고찰 + 빈도론적 네트워크 메타분석 (Network Meta-Analysis, NMA) 52개 RCT, 성인 근육성 측두하악장애 (Myogenous Temporomandibular Disorders, M-TMD) — 상담치료, 교합장치, 도수치료, 레이저, 건침, 국소마취제 (Local Anesthesia, LA)·보툴리눔독소 A (Botulinum Toxin-A, BTX-A) 주사, 근이완제, 최면·이완, 오존, 위약/무치료 비교 (검색 2018년 8월까지). 대부분의 치료가 위약보다

- `honnef-2022-stabilization-splints-signs-symptoms-muscular-tmd` [tmj] (HIGH-no-target, 'refut' · 반증)
  - **근거 문장**: A positive splint effect on muscular TMD could be neither confirmed nor refuted; splints are not shown to be superior to alternatives.
  - ▸ 출발(`honnef-2022-stabilization-splints-signs-symptoms-muscular-tmd`) 세줄: 근원성 측두하악장애 (Temporomandibular Disorders, TMD)에서 안정화 스플린트 (Stabilization Splint)를 다른 치료와 비교한 체계적 문헌고찰 (Systematic Review, SR); 6개 데이터베이스와 회색문헌 검색, 10편 포함 (초록에 메타분석 언급 없음). 스플린트군 (n = 160)은 압통역치·저작 시 통증·개구량·자발통·촉진통에서 다른 치료군 (n = 209)과 동등하다고 보고됨; 비뚤림위험 낮음 5편·일부 우려 5편; 모든 결과에서 근거 확실성

- `honnef-2022-stabilization-splints-signs-symptoms-muscular-tmd` [tmj] (HIGH-no-target, '반박' · 반박)
  - **근거 문장**: 스플린트의 긍정적 효과는 확인도 반박도 불가하며, 다른 치료 대비 우월성은 입증되지 않음.
  - ▸ 출발(`honnef-2022-stabilization-splints-signs-symptoms-muscular-tmd`) 세줄: 근원성 측두하악장애 (Temporomandibular Disorders, TMD)에서 안정화 스플린트 (Stabilization Splint)를 다른 치료와 비교한 체계적 문헌고찰 (Systematic Review, SR); 6개 데이터베이스와 회색문헌 검색, 10편 포함 (초록에 메타분석 언급 없음). 스플린트군 (n = 160)은 압통역치·저작 시 통증·개구량·자발통·촉진통에서 다른 치료군 (n = 209)과 동등하다고 보고됨; 비뚤림위험 낮음 5편·일부 우려 5편; 모든 결과에서 근거 확실성

- `honnef-2022-stabilization-splints-signs-symptoms-muscular-tmd` [tmj] (HIGH-no-target, 'refut' · 반증)
  - **근거 문장**: This systematic review (Cranio 2022; [DOI](https://doi.org/10.1080/08869634.2022.2047510); source: PubMed, PMID 35311479) asked whether stabilization splints improve signs and symptoms of muscular-origin TMD compared with other treatments. Ten articles were included after searching six databases and gray literature. Splints (n = 160) were reported to be as effective as other treatments (n = 209) a
  - ▸ 출발(`honnef-2022-stabilization-splints-signs-symptoms-muscular-tmd`) 세줄: 근원성 측두하악장애 (Temporomandibular Disorders, TMD)에서 안정화 스플린트 (Stabilization Splint)를 다른 치료와 비교한 체계적 문헌고찰 (Systematic Review, SR); 6개 데이터베이스와 회색문헌 검색, 10편 포함 (초록에 메타분석 언급 없음). 스플린트군 (n = 160)은 압통역치·저작 시 통증·개구량·자발통·촉진통에서 다른 치료군 (n = 209)과 동등하다고 보고됨; 비뚤림위험 낮음 5편·일부 우려 5편; 모든 결과에서 근거 확실성

- `boulatar-2026-effectiveness-occlusal-stabilization-splint-myogenous` [tmj] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: No supersession and no contradiction: the positive but low-certainty conclusion is consistent with the held conditional-adjunct view.
  - ▸ 출발(`boulatar-2026-effectiveness-occlusal-stabilization-splint-myogenous`) 세줄: 근육성 측두하악장애 (Myogenous Temporomandibular Disorders, TMD)에서 교합안정장치 (Stabilization Splint) 효과를 본 체계적 문헌고찰 (PRISMA; MEDLINE·Web of Science, 최종 검색 2022년 5월), RCT 10편·539명·평균 추적 6개월. 대부분의 시험이 통증(10편)·개구량(5편)·두통(2편)·삶의 질(4편)에서 기저치 대비 호전을 보고했으나, 초록에는 통합 효과추정치가 없고 근거 질은 낮음 (중등도-높은 비뚤림 위험,

- `ahmad-2021-low-level-laser-therapy-temporomandibular` [tmj] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: Trial verdicts were split: 18 studies showed LLLT efficacious for pain, 12 showed similar efficacy to placebo, controls, or other interventions, and 4 showed varied effects. Secondary outcomes responded variably. The authors conclude that LLLT appears efficient in diminishing TMD pain, is non-invasive and reversible with few adverse effects, yet also concede that no conclusive validation exists fo
  - ▸ 출발(`ahmad-2021-low-level-laser-therapy-temporomandibular`) 세줄: 측두하악장애 (Temporomandibular Disorders, TMD) 환자에서 저출력레이저치료 (Low-Level Laser Therapy, LLLT)를 평가한 무작위대조시험 (Randomized Controlled Trial, RCT) 37편(2000~2020년 6월, PubMed·Science Direct 2개 DB)의 메타분석 없는 체계적 문헌고찰 (Systematic Review, SR; J Med Life 2021). 18편은 LLLT가 TMD 통증에 효과적, 12편은 위약·대조군과

- `ma-2026-comparison-ranking-interventions-tmd` [tmj] (SOFT→zhu-2020-btx-painful-tmd-sr-ma, 'whereas' · 반면(대조))
  - **근거 문장**: - [[tmj/saini-2024-botulinum-toxin-tmd-sr-ma]] and [[tmj/zhu-2020-btx-painful-tmd-sr-ma]] — Zhu reports a significant pain benefit, whereas Saini concludes no benefit over placebo; this NMA agrees with Saini (reinforces). Its BTI-vs-BT comparison crosses the null (very low certainty), a more conservative estimate once compared within a broader intervention network with correct uncertainty propagat
  - ▸ 출발(`ma-2026-comparison-ranking-interventions-tmd`) 세줄: PROSPERO 등록 베이지안 랜덤효과 네트워크 메타분석 (14 RCT, TMD 근막통증증후군 성인 674명, 14개 중재 노드 vs 기본치료, 간쑤중의약대학 저자팀): 2025년 6월까지 영어 RCT 포함. 리도카인 주사(SUCRA 91.7%)·허혈성압박(88.7%)이 단기 통증 완화 순위 1·2위; PRP·레이저도 기본치료 대비 유의; 경구 근이완제는 추가 효과 없음; 보툴리눔 독소는 신뢰구간이 영점을 포함. 상위 2개 중재의 CINeMA 확실성은 매우낮음 — 네트워크 희박성(단일 시험 노드 
  - ▸ 대상(`zhu-2020-btx-painful-tmd-sr-ma`) 세줄: 턱관절장애 (Temporomandibular Disorders, TMD) 관련 근막통 (Myofascial Pain)에 대한 보툴리눔독소 A형 (Botulinum Toxin Type A, BTX-A) 체계적 고찰·메타분석(PubMed·Embase·Cochrane Library; 정성 20편, 통합 6편); 1차 결과는 VAS 통증, 2차는 최대개구량 (Maximum Mouth Opening, MMO)과 이상반응. 위약 대비 통증은 4주(평균차 −1.78, 95% CI −3.05~−0.52)와 24

- `christidis-2024-psychological-treatments-temporomandibular-disorder-pain` [tmj] (HIGH-no-target, 'overturn' · 결론 뒤집음)
  - **근거 문장**: No supersession: no held page's bottom line is overturned. No contradiction identified.
  - ▸ 출발(`christidis-2024-psychological-treatments-temporomandibular-disorder-pain`) 세줄: 유병 통증성 측두하악장애 (Temporomandibular Disorders, TMD)에 대한 심리 치료를 다룬 체계적 문헌고찰·메타분석 (PROSPERO CRD42022320106): 서술적 종합 RCT 18편, 메타분석 RCT 6편. 서술적 종합에서는 심리 치료가 표준 치료와 통증 면에서 동등해 보였고, 메타분석에서는 심리+표준+수기 치료 병행이 상담+표준 치료보다 통증 감소가 유의하게 컸다 (매우 낮은 근거 확실성). 심리 치료는 대체가 아닌 유망한 추가 치료이며, 메타분석 신호는 RCT 6

- `abrahamsson-2020-treatment-of-temporomandibular-joint-luxation` [tmj] (HIGH-no-target, 'Refut' · 반증)
  - **근거 문장**: - **Refutes the prolotherapy-for-luxation claim on controlled evidence**: across three placebo-armed trials (Mustafa 2018, Cömert Kiliç 2016, Refai 2011) dextrose was not consistently superior to placebo for mouth opening, pain or luxation frequency, and no concentration outperformed another.
  - ▸ 출발(`abrahamsson-2020-treatment-of-temporomandibular-joint-luxation`) 세줄: 메타분석 없는 체계적 리뷰 (systematic review without meta-analysis) — 무작위대조시험 (randomized controlled trial, RCT)만 포함하고 PubMed·Cochrane Library·Web of Science를 inception부터 2018년 3월 26일까지 검색, 초록 113건 → 전문 9편 → 최종 **RCT 8편·환자 338명**(급성 수동복원 3편 185명 / 재발성 탈구 주사 5편 153명). **수술 기법을 평가한 RCT는 0편**이

- `dinsdale-2025-effectiveness-conservative-interventions-temporomandibular-disorder` [tmj] (HIGH-no-target, 'overturn' · 결론 뒤집음)
  - **근거 문장**: - No supersession: no held page's bottom line is overturned.
  - ▸ 출발(`dinsdale-2025-effectiveness-conservative-interventions-temporomandibular-disorder`) 세줄: 성인 측두하악장애 (Temporomandibular Disorder, TMD)에서 비약물 보존 치료가 운동공포 (Kinesiophobia)와 통증 파국화 (Pain Catastrophizing)에 미치는 효과를 본 체계적 문헌고찰 (메타분석 없음; 12편, 815명, 평균 42.2세, 여성 85%, 대부분 근막·통증형 TMD). 인지행동치료 (Cognitive Behavioural Therapy, CBT), 통증 신경과학 교육 (Pain Neuroscience Education, PNE)+운동, 

- `christo-2005-discal-attachments-human-temporomandibular-joint` [tmj] (HIGH-no-target, 'Contradict' · 반박·충돌)
  - **근거 문장**: - Contradicted by Matsunaga 2009 (disc attachment of upper head in all 40 sides) and partly by Antonopoulou 2012 (disc-capsule insertion in 72%).
  - ▸ 출발(`christo-2005-discal-attachments-human-temporomandibular-joint`) 세줄: 사체 연속절편 해부연구 (애들레이드; 좌측 TMJ 10개 일괄 적출, 3–4 mm 간격 절편) — 관절원판의 전방·후방 부착이 외측·중앙·내측에서 어떻게 다른지 기술. 외측익돌근 상두 (superior head of Lateral Pterygoid Muscle, SLPM) 섬유가 원판에 직접 삽입된 예는 없었고 익돌근와 (pterygoid fovea)·중심건·관절낭 경유로 과두에 부착; 후방은 상판 (superior lamina)→연골성 외이도·고실부, 하판 (inferior lamina)→과두 

- `osama-2025-cbct-tmj-morphology-disc-displacement` [tmj] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: - The abstract says the superior space was smaller in both DD groups, but Table 4 shows control-vs-DDR SS not significant (2.8 vs 2.6 mm); only DDWR differed. The Discussion also says MS showed no significant group difference, contradicting the Results (P < .001). Table 4 values are reported as printed.
  - ▸ 출발(`osama-2025-cbct-tmj-morphology-disc-displacement`) 세줄: MRI와 DC/TMD로 정상 디스크(대조군), 복위성 관절원판 전위 (Disc Displacement with Reduction, DDR), 비복위성 관절원판 전위 (Disc Displacement without Reduction, DDWR)로 나눈 18-41세 147명 294관절(여 105, 남 42)의 CBCT에서 관절강, 하악와, 관절융기 경사, 하악과 경사, 하악과 형태를 측정한 후향적 연구. 대조군 대비 전방 관절강은 DDR 2.7 mm, DDWR 2.2 mm로 대조군 2.0 mm보다 컸

- `matsunaga-2009-muscles-attaching-tmj-articular-disc` [tmj] (HIGH-no-target, 'contradict' · 반박·충돌)
  - **근거 문장**: Authors interpret disc-attaching fibres as stabilizing the disc during mastication; the finding directly contradicts Christo 2005, and the disagreement is unresolved in our holdings.
  - ▸ 출발(`matsunaga-2009-muscles-attaching-tmj-articular-disc`) 세줄: 사체 일괄 해부연구 (도쿄; 일본인 사체 20구 40측, 남녀 각 10, 평균 79.6세) — 관절원판에 부착하는 모든 근속을 일괄(en-bloc) 박리로 조사. 전례에서 외측익돌근 상두 상면과 '중내측 근속 (midmedial bundle)'이 원판에 부착; 일부에서는 원판측두 근속 (discotemporal bundle)·관골하악근 (zygomaticomandibularis)·교근도 원판 전면에 부착 — 이들의 합벡터는 원판을 전방으로, 과두 부착근은 하악을 내측으로 당김. 저자는 원판 부착 
