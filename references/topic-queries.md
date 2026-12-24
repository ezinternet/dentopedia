# Topic Queries — PubMed 쿼리식 카탈로그

새 토픽 추가·쿼리 튜닝은 **이 파일과 `state.json`의 `topics`** 를 함께 고친다.
SKILL.md 본문은 건드리지 않는다.

## 쿼리 작성 규칙

- 핵심어는 동의어를 OR로 묶어 누락을 줄인다. MeSH가 안정적이면 `[MeSH Terms]` 병용.
- publication type은 `state.json`의 `ptyp` 배열로 관리하고, `sweep_state.py load`가 자동으로 절(clause)을 붙인다. 쿼리식 본문에는 ptyp를 직접 쓰지 않는 걸 권장(중복 방지).
- 날짜는 쿼리에 넣지 말 것 — `search_articles`의 `date_from` + `datetype=edat` 파라미터로 건다.
- 너무 넓으면 신규가 매주 수십 건씩 쌓여 큐가 범람한다. 토픽을 쪼개거나 핵심어를 좁혀라.

## ptyp 코드 (state.json에서 사용)

| 코드 | PubMed 태그 |
|---|---|
| RCT | Randomized Controlled Trial[Publication Type] |
| SR | Systematic Review[Publication Type] |
| MA | Meta-Analysis[Publication Type] |
| GUIDE | Guideline[Publication Type] |
| COHORT | Cohort Studies[MeSH Terms] |

기본 권장 조합은 RCT+SR+MA. 가이드라인을 따로 따라잡고 싶으면 GUIDE만 켠 별도 토픽을 만드는 게 깔끔하다.

## 시드 토픽

아래는 출발점일 뿐, 네 관심 도메인에 맞춰 쪼개고 늘려라.

### implant
```
(dental implant OR osseointegration OR peri-implantitis OR "implant stability" OR osseodensification)
```
세분 예: `implant-loading`(progressive loading, ISQ/RFA), `implant-soft-tissue`(keratinized mucosa, soft tissue augmentation), `implant-grafting`(GBR, socket shield, TSFE).

#### implant-iip (검증된 보정판 — 노이즈 차단 실측 완료)
IIP(immediate implant placement)는 핵심어를 풀어 쓰면 osseodensification·ridge augmentation·macrogeometry 등이 "immediately…" 부수표현 때문에 딸려온다(실측: 풀어쓰기 32건 중 노이즈 12건). 반드시 phrase(`[tiab]`)로 묶는다:
```
("immediate implant placement"[tiab] OR "immediately placed implant"[tiab] OR "immediate placement"[tiab] OR "immediate implantation"[tiab])
```
주의: PubMed는 IIP를 `Immediate Dental Implant Loading[MeSH]`로 색인해 IIL(즉시부하)과 섞는다. 식립만 노린다면 abstract 확인 단계에서 IIL(immediate loading/provisionalization)을 한 번 더 분리할 것. MeSH 단독 의존 금지.

#### implant-iip-success-criteria (서베일런스 2026-11-17 등록)
"기준 가이드" = 증례선택·성공/생존 판정 기준·분류체계·컨센서스·의사결정 프레임워크. IIP phrase에 criteria 축을 교차시킨다(유방 재건 immediate implant 노이즈는 제목 스크리닝에서 제거):
```
("immediate implant placement"[tiab] OR "immediately placed implant"[tiab] OR "immediate placement"[tiab] OR "immediate implantation"[tiab])
AND (classification[tiab] OR criteria[tiab] OR guideline*[tiab] OR consensus[tiab] OR indication*[tiab] OR "case selection"[tiab] OR "decision-making"[tiab] OR "success rate"[tiab] OR survival[tiab])
```
보완 축(별도 실행): `("extraction socket"[tiab] AND classification[tiab])`, `(immediate implant[tiab] AND (consensus[tiab] OR "position paper"[tiab]))`. 1차 스크리닝 결과 108개 후보 중 신규·on-topic 4편 인제스트(42689035, 41590814, 40900554, 36196906); PMC 전문 없는 컨센서스 3종(40900553/54/55)·40007328은 전문 확보 대기.

### endo
```
(root canal OR endodontic OR "vital pulp therapy" OR "pulp capping" OR "irrigation activation")
```
세분 예: `endo-single-multi`(single-visit vs multi-visit), `endo-glidepath`, `endo-EAL`(electronic apex locator accuracy).

### perio
```
(periodontitis OR "scaling and root planing" OR "keratinized mucosa" OR "soft tissue augmentation")
```

### prostho
```
(zirconia OR "immediate dentin sealing" OR "resin cement" OR "vertical dimension of occlusion")
```

### pharma
```
(NSAID OR antibiotic prophylaxis OR antithrombotic OR "local anesthetic") AND (dentistry OR dental OR oral surgery)
```
약리 토픽은 치과 한정어(dentistry/dental/oral)를 AND로 묶지 않으면 의과 문헌이 범람한다.

### oral-medicine
```
("burning mouth syndrome" OR "oral lichen planus" OR halitosis OR "topical anesthesia")
```

### cracked-tooth
```
("cracked tooth"[tiab] OR "cracked teeth"[tiab] OR "cracked tooth syndrome"[tiab] OR "incomplete tooth fracture"[tiab] OR "incomplete crown fracture"[tiab] OR "tooth crack"[tiab] OR "cuspal fracture"[tiab])
```
niche 토픽 — RCT/SR/MA 전 기간 누계 ~17건뿐. `[tiab]` phrase 필수("tooth fracture" 단독은 root fracture·외상까지 범람). `"vertical root fracture"`는 별개 entity라 제외. ptyp는 RCT/SR/MA로 좁혀도 연 수건 수준이라 noise 적음. 시드 sweep(2026/06/19): SR+MA 3 + RCT 1 적립. **철회 1건(PMID 38517822, Technol Health Care SR)** 은 screened-seen 처리해 영구 제외.

### c-shaped-canal
```
("C-shaped canal"[tiab] OR "C-shaped canals"[tiab] OR "C-shaped root canal"[tiab] OR "C-shaped root canals"[tiab] OR "C-shaped configuration"[tiab] OR "C-shaped root canal system"[tiab])
```
C자형 근관(주로 하악 제2대구치) 해부·치료. niche — RCT/SR/MA 전 기간 7건뿐, 대부분 CBCT 유병률·in vitro라 high-evidence 적음. wiki/endodontics/anatomy에 C-shaped 페이지 다수 기보유 → **DOI 교차 dedup 필수**(seen만으로 부족; 시드 sweep에서 yousefi-2025 PMID 41126141이 이미 위키 보유로 제외됨). 시드 sweep(2026/06/19): 신규 2건(40410308 Sci Rep MA OA:PMC, 41042605 Indian JDR SR+MA) 적립, 5건 screened-seen(기보유 1 + 노후/tangential 4).

### clear-aligner
```
("clear aligner"[tiab] OR "clear aligners"[tiab] OR "aligner therapy"[tiab] OR "Invisalign"[tiab] OR "thermoplastic aligner"[tiab] OR "orthodontic aligners"[tiab])
```
투명교정. 활발한 분야 — RCT/SR/MA 전 기간 ~140건. BMC Oral Health·Prog Orthod·PLoS One·Sci Rep 계열이 PMC OA라 ingest 용이. wiki orthodontics 카테고리는 TAD/biology 중심이라 aligner 임상은 신규 축. 시드 sweep(2026/06/20): 7건 적립, fonseca-planells-2026(상악확장 SR+MA, growing) ingest. category는 `orthodontics`.

### pediatric-dentistry
```
("primary teeth"[tiab] OR "primary molar"[tiab] OR "primary molars"[tiab] OR "deciduous teeth"[tiab] OR pulpotomy[tiab] OR "Hall technique"[tiab] OR "stainless steel crown"[tiab] OR "paediatric dentistry"[tiab] OR "pediatric dentistry"[tiab])
```
소아치과 — 매우 광범위(RCT/SR/MA 전 기간 ~1570건). 핵심 임상어(유치·pulpotomy·Hall·SSC)로 좁혀도 물량 많음 → 최신순 triage 후 OA·고가치만 ingest. 의과 소아 범람 방지 위해 치과어 phrase 사용. ingest는 material/category에 맞춰 분산(예: HVGIC RCT→glass-ionomer, pulpotomy→endodontics/vpt, MIH→caries). 시드 sweep(2026/06/20): 7건 적립, ali-eldin-2026(giomer vs HVGIC 유구치 RCT)→glass-ionomer ingest. 하위 세분 토픽: `primary-pulpotomy-ssc`.

### primary-pulpotomy-ssc
```
(pulpotomy[tiab] OR "stainless steel crown"[tiab] OR "stainless steel crowns"[tiab] OR "preformed metal crown"[tiab] OR "preformed metal crowns"[tiab] OR "Hall technique"[tiab] OR "preformed crown"[tiab] OR "preformed crowns"[tiab]) AND ("primary tooth"[tiab] OR "primary teeth"[tiab] OR "primary molar"[tiab] OR "primary molars"[tiab] OR deciduous[tiab] OR "primary dentition"[tiab] OR pediatric[tiab] OR paediatric[tiab])
```
pediatric-dentistry의 세분 — 유치 펄포토미 + SSC/Hall technique. RCT/SR/MA 전 기간 ~302건(활발). ingest 분산: Hall/SSC→`caries`, pulpotomy→`endodontics/vpt`. 시드 sweep(2026/06/20): 7건 적립, konukman-turker-2026(Hall vs modified HT RCT, OA:PMC)→caries · chawla-2026(펄포토미 vs 펄펙토미 SR+MA, abstract-only)→endodontics/vpt ingest. 1건 screened-seen(41317129 neuromodulation MIH 마취, 토픽 외).

### plaque (치과 플라그 / dental biofilm)
```
("dental plaque"[tiab] OR "dental biofilm"[tiab] OR "supragingival plaque"[tiab] OR "plaque control"[tiab] OR "plaque index"[tiab])
```
플라그 핵심어는 `[tiab]` phrase로 묶는다 — 안 묶으면 "biofilm" 단독이 미생물학·산업 표면 문헌까지 끌어온다.
ingest 라우팅: 바이오필름 생태·매트릭스 기전 → `oral-microbiology`, 플라그 control RCT(칫솔·구강세정제) → `periodontics`/위생, 식이·우식 연계 → `caries`.

### toothpick-method (이쑤시개법 / Watanabe method)
```
("toothpick method"[tiab] OR "Watanabe method"[tiab] OR "toothpick technique"[tiab]) AND (toothbrush*[tiab] OR toothbrushing[tiab] OR plaque[tiab] OR gingiv*[tiab] OR periodont*[tiab] OR "oral hygiene"[tiab] OR dental[tiab] OR "peri-implant"[tiab])
```
**ptyp 비움 필수** — 초niche(전체 7편)라 RCT/SR/MA로 좁히면 거의 다 빠진다.
**치과 앵커(AND절) 필수** — `"toothpick method"` 단독은 식물병리(균접종법)·화학(Watanabe transference)·바닐라 수분 등 비치과 문헌이 압도(원쿼리 39편 중 절반 이상 노이즈). 앵커 추가 시 7편으로 정제됨.
ingest 라우팅: 칫솔질법 효능 SR/RCT → `periodontics`, peri-implant mucositis 적용 → `implants/peri-implantitis`.

### floss-interdental (치실 · 치간칫솔 · 구강세정기)
```
("dental floss"[tiab] OR flossing[tiab] OR "interdental brush"[tiab] OR "interdental brushes"[tiab] OR "interproximal brush"[tiab] OR "interdental cleaning"[tiab] OR "interdental aids"[tiab] OR "oral irrigator"[tiab] OR "water flosser"[tiab])
```
**노이즈 주의** — `flossing`/`floss` 단독은 스포츠·물리치료의 **"tissue flossing"(압박밴드 ROM 기법)** 문헌을 다수 끌어온다(발목 ROM·요통 RCT 등). ptyp(RCT/SR/MA)로도 안 걸러지므로 abstract 단계에서 dental 여부 확인 필수.
ingest 라우팅: 치실/치간칫솔/구강세정기 효능 RCT·SR → `periodontics`, 교정환자 위생 한정 시 `orthodontics` 고려, 식편압입 맥락 → `food-impaction`.

### water-flosser (워터픽 · 구강세정기 · dental water jet)
```
("oral irrigator"[tiab] OR "oral irrigators"[tiab] OR "oral irrigation"[tiab] OR "water flosser"[tiab] OR "water flossing"[tiab] OR "water jet"[tiab] OR "dental water jet"[tiab] OR Waterpik[tiab] OR "powered irrigation"[tiab]) AND (toothbrush*[tiab] OR plaque[tiab] OR gingiv*[tiab] OR periodont*[tiab] OR interdental[tiab] OR "oral hygiene"[tiab] OR "peri-implant"[tiab] OR orthodontic[tiab])
```
`floss-interdental`의 워터픽 특화 분기. **치과 앵커(AND절) 필수** — `"oral irrigation"` 단독은 비강·창상 세척 등 비치과 문헌을 끌어온다. 교정환자 oral-irrigator RCT/SR이 다수라 중복 ingest 주의(이미 yiamwattana-2025 SR+MA 보유) — 새 각(치주염 보조·임플란트·WF vs 치간칫솔)만 선별.

### implant-primary-stability (초기고정력 / ITV / ISQ · RFA)

**목적**: 임플란트 초기고정력(Primary Stability)·식립토크(Insertion Torque Value, ITV)·ISQ·RFA에 영향을 미치는 변수들을 추적. 기존 `implant` 토픽보다 더 좁은 stability-specific 감시.

```
("insertion torque"[tiab] OR "primary stability"[tiab] OR "initial stability"[tiab] OR "insertion torque value"[tiab] OR ISQ[tiab] OR "resonance frequency"[tiab]) AND ("dental implant"[tiab] OR implant[tiab] OR osseointegration[tiab])
```

**노이즈 주의**:
- `ISQ` 단독은 비치과 두문자어와 겹칠 수 있음 — `AND (dental implant[tiab] OR implant[tiab])` 앵커 필수.
- `"resonance frequency"` 단독은 물리/공학 문헌 다수 → AND 앵커로 차단됨.

**ptyp**: RCT + SR + MA (volume 적당, 연 30~60건 예상).

**주요 변수 축** (ingest 우선순위 판단 기준):
1. 골밀도·골질(HU, D1~D4) × ITV / ISQ
2. 임플란트 매크로 디자인(tapered vs cylindrical, thread depth/pitch/angle) × ITV / ISQ
3. 오스테오토미 프로토콜(sequential / osseodensification / undersized) × ITV / ISQ
4. 부위(상악 vs 하악, 전치 vs 구치, 즉시식립 vs 지연) × ITV / ISQ
5. ITV ↔ ISQ 상관성·해리(ITV 높다고 ISQ 반드시 높지 않음 — 근거 축적 필요)
6. ITV / ISQ 임계값 × 부하 결정

**라우팅**: `wiki/implants/isq/` + 오버뷰 `implants-isq-stability-ladder` · `isq-loading-threshold`.

### implant-prosthetic-screw-torque (보철 세팅 최종토크 / 전하중 / 나사풀림)

**목적**: 보철물 세팅 시 **최종 체결 토크 (Final Tightening Torque)** 축 — 전하중 (Preload) 형성, 토크 손실 (Torque Loss), 재조임 (Retightening) 프로토콜, 토크렌치 (Torque-Limiting Device, TLD) 정확도, 나사 코팅·오염, 연결부 설계가 풀림에 미치는 영향. `implant-primary-stability`(식립 토크)와 **다른 축**이다 — 저쪽은 골-픽스쳐 계면, 이쪽은 픽스쳐-지대주-보철 나사 계면.

```
("torque loss"[tiab] OR preload[tiab] OR "removal torque"[tiab] OR "tightening torque"[tiab] OR "torque-limiting"[tiab] OR "torque limiter"[tiab] OR retightening[tiab] OR "re-tightening"[tiab] OR "settling effect"[tiab] OR "screw loosening"[tiab] OR "final torque"[tiab] OR "torque accuracy"[tiab] OR "torque application"[tiab] OR "reverse torque"[tiab] OR detorque[tiab] OR "closing torque"[tiab]) AND ("dental implant"[tiab] OR "dental implants"[tiab] OR "implant abutment"[tiab] OR "abutment screw"[tiab] OR "implant-supported"[tiab] OR "implant prosthesis"[tiab] OR "screw-retained"[tiab])
```

**ptyp**: 없음(`[]`) — 이 축의 근거는 **in vitro 기계시험과 bench SR/MA가 지배적**이라 RCT/SR/MA 필터를 걸면 코어를 놓친다. 대신 tiab 앵커로 좁힌다.

**노이즈 주의**:
- `preload` 단독은 심장·정형외과·공학 문헌 대량 → 반드시 임플란트 앵커 유지.
- `"screw loosening"`은 정형외과(척추·고관절) 나사 풀림 다수 → `"dental implant"`/`"implant abutment"` 앵커 필수.
- 표면처리·골유착 논문이 `"removal torque"`(동물 실험 제거토크)로 섞여 들어온다 — 초록 단계에서 픽스쳐 제거토크(골유착 지표)와 **나사 제거토크(전하중 지표)**를 구분할 것. 후자만 이 토픽.

**주요 변수 축** (ingest 우선순위 판단 기준):
1. 체결 프로토콜 — 초기 토크 → 재조임 시점(2분 vs 5분 vs 10분) → 재조임 횟수 상한
2. 토크 손실 정량 — 세틀링 + 동적 피로 후 잔류 전하중 비율
3. 토크 전달 기기 — friction vs spring vs beam/single-value, 시야각·가속도·노화·멸균
4. 나사 계면 개입물 — 코팅(PTFE·DLC·GapSeal), 윤활, 오염(혈액·석고·타액)
5. 연결부·지대주 설계 — conical vs hex, MUA 각도, CAD-CAM vs stock, Ti-base vs direct-to-abutment
6. 임상 결과·진단 — 나사 풀림 발생률, RFA/방사선 기반 조기 탐지

**라우팅**: `wiki/prosthetic-materials/abutment-screw/` + 오버뷰 `abutment-screw-preload-joint-stability-overview`.

### antibiotic-dental (치과 항생제 · 항균 치료)

```
(amoxicillin[tiab] OR clindamycin[tiab] OR metronidazole[tiab] OR azithromycin[tiab] OR doxycycline[tiab] OR "antibiotic prophylaxis"[tiab] OR "antibiotic stewardship"[tiab] OR "antimicrobial resistance"[tiab] OR "antibiotic prescribing"[tiab] OR "antibiotic therapy"[tiab]) AND (dental[tiab] OR dentistry[tiab] OR odontogenic[tiab] OR "oral infection"[tiab] OR "tooth extraction"[tiab] OR endodontic[tiab] OR periodontal[tiab] OR "implant surgery"[tiab])
```

**목적**: 치과 항생제 전반 — 예방적 항생제 (Antibiotic Prophylaxis), 치성감염 치료, 항생제 내성 (Antimicrobial Resistance), 처방 패턴·스튜어드십 (Antibiotic Stewardship), 개별 약물(아목시실린·클린다마이신·메트로니다졸·아지스로마이신·독시사이클린) 효능·부작용.

**노이즈 주의**:
- `antibiotic prophylaxis` 단독은 심혈관·정형외과 예방 문헌 대거 포함 → `AND dental` 앵커 필수.
- `antimicrobial resistance` 단독은 비치과 감염내과 문헌 압도 → 앵커 유지.
- `metronidazole` 단독은 소화기·부인과도 포함 → AND 앵커로 차단.

**ptyp**: RCT + SR + MA. volume 중간(연 50–100건 예상).

**주요 변수 축** (ingest 우선순위):
1. 예방적 항생제 필요성 논쟁 — 심장판막·인공관절 환자 치과 시술 전 항생제 권고/근거
2. 치성감염(Odontogenic Infection) 항생제 선택 — amoxicillin vs clindamycin vs amoxicillin+clavulanate
3. 임플란트 수술 전후 항생제 — 생존율·합병증 영향 (SR+MA)
4. 발치 후 항생제 — 예방 효과 vs 내성 위험 trade-off
5. 항생제 스튜어드십 / 처방 패턴 — 치과의사 처방 습관·부적절 처방률
6. 항생제 알러지 교차반응 — 페니실린 알러지 환자 대안 약물
7. 메트로니다졸 병용 — 페리오·근관 감염 병용요법 근거
8. 항생제 내성 — 구강 내 내성균 실태, 처방 연계

**라우팅**: `drug/` (항생제 임상) + `implants/peri-implantitis` (임플란트 주위염 항생제) + `periodontics` (치주 항생제 보조요법) + `endodontics` (근관 항생제) + 오버뷰 `antibiotic-dental-decision-ladder` (신설 가능).

### insadol-egatan (인사돌 · 이가탄)

```
(Insadol[tiab] OR ("Magnoliae cortex"[tiab] AND "Zea mays"[tiab]) OR (carbazochrome[tiab] AND (dental[tiab] OR periodontal[tiab] OR gingival[tiab])))
```

**목적**: 인사돌(Magnoliae cortex + Zea mays L. 추출물)과 이가탄(carbazochrome + lysozyme + vitamin C + E 복합제)에 관한 임상·기초 문헌 추적.

**ptyp 비움** — 전체 문헌이 ~15편 수준의 초niche 토픽. RCT/SR/MA로 좁히면 사실상 검색 결과 없음.

**현황 (2026-06-19 기준)**: PubMed 전수 12편 — 모두 seen_pmids 등록 완료.
- 인사돌 현대 근거: `kim-2024` (개 동물), `kim-2018` (RAW264.7 in vitro), `hong-2019` (이가탄 RCT, n=93)
- `choi-2015` (인사돌 통계 유효성 비판)
- 나머지 8편 (1967–1991, 폴란드·헝가리·독일·프랑스어, 초록 없음) — 인제스트 가치 없음

**주요 성분 대응**:
- 인사돌: Magnoliae Cortex 추출물 + Zea mays L. 추출물 → NF-κB 억제, 항염
- 이가탄: carbazochrome 10mg + tocopherol acetate 10mg + ascorbic acid 80mg + lysozyme 60mg

**라우팅**: `drug/` (임상 효능 RCT), `periodontics/` (치주 보조요법), `evidence-appraisal/` (통계 방법론 비판).

---

### pdrn (폴리뉴클레오티드 / PDRN 치과 적용)

```
(PDRN[tiab] OR polydeoxyribonucleotide[tiab] OR "poly deoxyribonucleotide"[tiab] OR "polynucleotide"[tiab]) AND (dental[tiab] OR dentistry[tiab] OR implant[tiab] OR periodontal[tiab] OR endodontic[tiab] OR oral[tiab] OR osseointegration[tiab] OR "bone regeneration"[tiab] OR osteoblast[tiab] OR osteoclast[tiab] OR TMJ[tiab] OR "temporomandibular"[tiab])
```

**목적**: 치과 영역 PDRN — 골 재생(GBR·발치와·상악동), 연조직 증대, TMJ 주사 치료(prolotherapy), MRONJ 세포보호, 임플란트 골유착, in vitro 기전 연구.

**노이즈 주의**: `polynucleotide` 단독은 분자생물학·비치과 주사 미용 문헌 대거 포함. `PDRN` 단독은 비교적 깨끗하나 AND 치과 앵커 필수.

**ptyp**: RCT + SR + MA (현 volume 연 20~40건 예상 — 아직 소량 토픽).

**주요 변수 축**:
1. 골 재생 — GBR·ARP·상악동 내 PDRN soaking/주사 효과 (BIC·new bone area)
2. 연조직 — KT 증대·연조직 볼륨(SCT 대비)
3. TMJ prolotherapy — PDRN vs dextrose 통증·MMO
4. MRONJ 세포보호 기전 (TBK1·PKB·ROS 경로)
5. in vitro 기전 — 오스테오블라스트/오스테오클라스트 선택적 효과 (A2A 수용체)
6. 발치 후 통증 관리 (human RCT)

**라우팅**: `pdrn/` + 오버뷰 `pdrn-dentistry-evidence-synthesis`.

**현황 (2026-11-21)**: `wiki/pdrn/` 25편 보유. 2026-11-21 서베일런스 edat 2026/09/21–11/21 창 신규 3편 **인제스트 완료**: 43017077 → [[pdrn/lee-2026-polydeoxyribonucleotide-and-polynucleotide-effects-in]](비치과 근골격계 SR이나 TMJ·최대개구 포함, PMC OA) · 43059186 → [[pdrn/lee-2026-early-bone-regeneration-with-different]](토끼 두개골 결손 PDRN 제형 A/B/C head-to-head — 위키 제형 표준화 공백, JPIS publisher OA) · 42883322 → [[pdrn/jeong-2026-polydeoxyribonucleotide-promotes-longitudinal-bone-growth]](전신 성장판·간 IGF-1/JAK2-STAT5 기전, **cross-domain·기전 참고용**, PMC OA). pdrn `last_run_edat` 2026/11/21. 이전 2026-06 신규: jeon-2026 (in vitro 기전 — 오스테오블라스트 선택적 활성화, 오스테오클라스트 무영향).

---

### botulinum-toxin (보툴리눔 독소 / BTX 치과 적용)

```
("botulinum toxin"[tiab] OR "botulinum toxin type A"[tiab] OR BoNT-A[tiab] OR BTX-A[tiab] OR onabotulinumtoxinA[tiab] OR incobotulinumtoxinA[tiab] OR abobotulinumtoxinA[tiab] OR Botox[tiab] OR Xeomin[tiab] OR Dysport[tiab]) AND (dental[tiab] OR dentistry[tiab] OR bruxism[tiab] OR masseter[tiab] OR temporalis[tiab] OR TMD[tiab] OR "temporomandibular"[tiab] OR "gummy smile"[tiab] OR orofacial[tiab] OR "myofascial pain"[tiab])
```

**목적**: 치과 BoNT-A — TMD/근육성 통증, 수면 브럭시즘, 교근 비대·심미, gummy smile, 임플란트 골유착 영향.

**노이즈 주의**: `Botox` 단독은 피부과·성형외과 미용 문헌 압도. `bruxism` + `masseter` 앵커로 치과 한정 가능하나 완벽하지 않음 — abstract 단계에서 치과 맥락 확인 필수.

**ptyp**: RCT + SR + MA (volume 중간; 연 50~100건 예상 — ptyp 없이 하면 범람).

**주요 변수 축**:
1. TMD/근육성 통증 — BoNT-A vs 위약·스플린트·물리치료 효능 비교
2. 수면브럭시즘 — EMG·교합력·통증·수면질(PSQI) 개선
3. 저작근 형태 변화 — 두께 감소·탄성 회복 타임라인 (초음파 elastography)
4. 하악골 형태 — 피질골 두께·하악각 방사선학적 변화
5. gummy smile / lip aesthetics — 주사 부위·용량·지속 기간
6. 임플란트 골유착에 대한 BoNT-A 근마비 영향 (동물 연구)
7. 제제 비교 — Botox(ona) vs Xeomin(inco) vs Dysport(abo)

**라우팅**: `botulinum-toxin/` (주 카테고리) + `tmj/` (TMD 중첩) + `implants/` (골유착 영향).

**현황 (2026-06-19)**: 26편 보유. 2026-06 신규: angelo-2026(Xeomin TMD), abdulrahman-2026(2yr VAS), eberlikose-2026(골 형태), hira-2026(수면질), aldosari-2026(SR+MA 스플린트vs보톡스), yan-2025(USE elastography), ergezen-2025(수면브럭시즘 수면질).

---

### toothpaste (투쓰페이스트 / dentifrice)
```
(toothpaste[tiab] OR dentifrice[tiab] OR dentifrices[tiab])
```
**초고volume**(RCT/SR/MA만 1700+편) — sweep는 newest-first로 받아 **하위 테마별 1~2편**만 선별. 주요 축: 불소/항우식(고불소·아르기닌·NaF), 지각과민(SnF₂·바이오글라스·NovaMin·아르기닌), 항침식(stannous), 미백(blue covarine·과산화물), 치석(SnF₂+zinc), 천연/허브, 의치세정. DH(지각과민) RCT가 특히 많아 중복 주의. 라우팅: 항우식→`caries`, 지각과민→`dentin-hypersensitivity`, 침식→`dental-erosion`, 미백/연마→`dental-materials`.

---

### implant-submerged-fixture (매몰식 vs 비매몰식 식립 / fixture 프로토콜)

```
("submerged implant"[tiab] OR "submerged implants"[tiab] OR "non-submerged"[tiab] OR "nonsubmerged"[tiab] OR "submerged healing"[tiab] OR "submerged placement"[tiab] OR "submerged technique"[tiab] OR "submerged approach"[tiab]) AND ("dental implant"[tiab] OR "dental implants"[tiab] OR "oral implant"[tiab] OR "oral implants"[tiab] OR "implant fixture"[tiab] OR "implant fixtures"[tiab] OR osseointegration[tiab])
```

**목적**: fixture 매몰 여부(submerged vs non-submerged healing, 2차 수술 유무)가 생존율·크레스탈 골소실·연조직 치유에 미치는 영향. `implant` 상위 토픽과 `implant-primary-stability` 사이의 중간 해상도 축.

**노이즈 실측 (2026-10-04 시드 sweep)**:
- 코어 쿼리(위 문장 그대로) = **411편** 전 기간, `+RCT/SR/MA` = **57편** → ptyp 켜면 triage 물량이manageable.
- 6쿼리 합집합 스윕(761 unique PMID, 쿼리별 retmax 200 상한)에서 **대량 노이즈는 3군데에 집중**: ① 2-piece zirconia 임플란트 시트(zirconia는 통상 `submerged`(피복)·`two-piece`와 짝지어 서술됨) ② whole-arch / full-arch fixed prosthesis 리뷰 ③ peri-implantitis 치료·.Diagnostics. 셋 다 `[tiab]` 앵커로 걸러지지 않으므로 **abstract 단계에서 dental fixture 프로토콜 비교인지부터 확인**할 것.
- **ptyp를 비우면 411편 전체가 살아난다** — Brånemark 원형 2단계 코호트, Albrektsson 원격 교부 등 **고전 submerged 1차 논문**이 여기 실려 있다. 매몰식 프로토콜의 원론을 다시 잡아야 할 때는 ptyp 빈 토픽을 임시로 쓴 뒤 되돌릴 것.

**주요 변수 축** (ingest 우선순위):
1. 매몰식 vs 비매몰식 × **생존율** 및 조기실패(early failure) / 만기실패(late failure) 분리
2. 매몰식 vs 비매몰식 × **크레스탈 골소실(MBL)** — 이 축이 논문 간 불일치 최대 지점(§tension 참조)
3. 연결형태(internal hexagonal / conical / tapered)가 매몰식 효과에 미치는 **교차축**(두 토픽의 접합점)
4. 매몰식 vs 비매몰식 × 연조직 치유·점막염·미용적 결과
5. 2차 수술(second-stage surgery) 시점·방식(closed/open, flap vs flapless)

**라우팅**: 실패·생존율 → `implants/survival`, 골소실 → `implants/mbl`, 프로토콜·임상성능 → `implants`. 선행 근거: `kim-2022-abutment-connection-mbl-survival`(연결형태→MBL)이 `implants/mbl`에 있음.

**현황 (2026-10-04)**: ingest 4편 — `moustafa-ali-2018`(SR+MA), `troiano-2018`(SR+MA+TSA, `implants/survival`), `al-amri-2016`(SR, `implants/mbl`), `wu-2018`(5년 회고적, internal hexagonal).

**tension (파일에 이미 기록)**: MBL 축에서 세 편이 서로 어긋난다 — Moustafa Ali는 submerged에서 **유의한 증가**(MD 0.12 mm), Al Amri는 **무차이**, Troiano은 **비매몰형이 유리**(0.13 mm). 조기실패는 Troiano만 비매몰형에 +2% 페널티. 단일 "정답"을 내지 말고 축별로 쪼개 참조할 것.

---

### implant-internal-connection (내부형 연결 / internal connection · conical · hex · tapered)

```
("internal connection"[tiab] OR "internal connections"[tiab] OR "internal hex"[tiab] OR "internal hexagon"[tiab] OR "internal hexagonal"[tiab] OR "internal tapered"[tiab] OR "internal torque"[tiab] OR "internal screw"[tiab]) AND ("dental implant"[tiab] OR "dental implants"[tiab] OR "implant abutment"[tiab] OR "implant abutments"[tiab] OR "implant fixture"[tiab] OR "dental implant-abutment"[tiab])
```

**목적**: fixture–abutment **연결 설계**(internal conical vs internal tapered vs internal hexagonal vs non-tapered vs external hex)의 임상·방사사·기계적 결과. `implant-submerged-fixture`의 형제축이며, 두 토픽의 교차점(내부 hex 임플란트에 매몰식 vs 비매몰식 비교)이 `wu-2018`로 이미 기보유.

**노이즈 실측 (2026-10-04 시드 sweep)**:
- 코어 쿼리 = **457편** 전 기간, `+RCT/SR/MA` = **44편**.
- `internal connection`은 fixture 종류에 구애되지 않고 **수술 가이드·유인치·부하요법· abutment 색인 문헌**까지 모인다 — 반드시 `dental implant OR implant abutment OR implant fixture` 앵커를 유지할 것(앵커 제거 시 치과 외 문헌이 압도).
- `internal torque`·`internal screw`는 대개 **기계적 micromotion·유격 시험(in vitro)**이라 clinical evidence tier가 낮다. `design[tiab]` 결합으로 clinical-only 축을 더 좁힐 수도 있음.
- **ptyp 비우면 고전 코호트가 열린다** — 수정체 원판 스크류 유지형 코호트, 구형 internal hex 설계의 5~10년 생존 코호트가 여기 실려 있다.

**주요 변수 축** (ingest 우선순위):
1. internal conical vs **non-conical**(내부 평측 / butt-joint) — MBL·생존율
2. internal **tapered** vs internal **nontapered** — 미세변위·Retainer loosening·MBL
3. internal **hexagonal**(모서리 유닛 수) vs internal **conical** — 콜스탈 크림프, AOF 증가 여부
4. 연결형태 × 매몰식/비매몰식(2차 수술 존재가 미seal을 바꾸므로)
5. 연결형태 × **점막염·연조직 seal** 및 생물학적 실패
6. one-piece(연결 자체가 없음) vs two-piece(내부 연결) — `liu-2021`↔`pirc-2026`이 이 축에서 서로 반대 결론

**라우팅**: MBL·치주 기준 → `implants/mbl`, 연결 생존·실패 → `implants/survival`, 설계 비교·임상성능 → `implants`.

**현황 (2026-10-04)**: ingest 4편 — `rodrigues-2023`(SR+MA), `yu-2020`(SR+MA), `walter-2022`(RCT, PMC 전문 — 두 2-piece 시스템 8년 추적), `liu-2021`(SR+MA, one-piece vs two-piece). 큐 잔여 3편: `34830709`(PMID, J Clin Med RCT pilot, PMC8621760), `36382704`(structured review), `37654392`(PMID, PMC10466507, one- vs two-piece).

**주의**: `walter-2022` 출판사 초록은 분모 오타(6/24, 12/25)가 있고 본문(PMC9303227)은 35.7% vs 16.7% 임플란트 레벨 기술적 합병증을 보고 — 분모를 인용할 때 항상 PMC 전문 값 사용.

---

### all-on-x (All-on-4/6/X · full-arch 임플란트 고정성 보철)

```
(("all-on-four"[tiab] OR "all on four"[tiab] OR "allonfour"[tiab] OR "all-on-4"[tiab] OR "all on 4"[tiab] OR "allon4"[tiab] OR "all-on-six"[tiab] OR "all-on-6"[tiab] OR "allon six"[tiab] OR "all-on-x"[tiab] OR "allonx"[tiab]) OR (("full-arch"[tiab] OR "full arch"[tiab] OR "full-mouth"[tiab] OR "full mouth"[tiab]) AND implant*[tiab]))
```

**목적**: 무치악 고정성 풀아치 임플란트 보철(all-on-four/six, 경사 임플란트, 전악 즉시부하)의 RCT·SR·MA 추적. 기존 `implant` 상위 토픽에서 "full-arch/prosthesis 문헌이 노이즈"로 걸러져 왔던 축을 전용 토픽으로 승격 — `wiki/implants/full-arch/` 폴더 및 `full-arch-fixed-four-vs-six-implants-overview`와 1:1 대응.

**노이즈 실측 (2026-10-07 시드 sweep)**:
- 전 기간 `+RCT/SR/MA` = **159편** (코어 all-on-4/6/x 구문 19 + full-arch×implant 122 + full-mouth×implant 27, 합집합). full-arch×implant 문헌이 대다수 — orthodontic mini-implant "full arch" 문헌·full-arch fixed prosthesis(치아지지) 리뷰 등이 섞이므로 **abstract 단계 topical 확인 필수**.
- `"all-on-x"[tiab]` phrase는 PubMed에서 0건 — 하이픈/숫자 변형(all-on-four/4/6·allonfour 등)을 나열해야 잡힌다.
- ptyp를 RCT/SR/MA로 고정해야 물량이 manageable. 생존 코호트(Caramés 943명, La Monaca 등)는 COHORT를 별도로 켜야 열린다 — 필요 시 ptyp 임시 변경.

**주요 변수 축** (ingest 우선순위):
1. all-on-4 vs all-on-6 vs all-on-x — 생존율·합병증·MBL (overview `full-arch-fixed-four-vs-six-implants-overview`의 임상 축 보강)
2. 경사 원위 임플란트(tilted) vs 축방향 — MBL·응력·생존 (szabo-2022 기보유)
3. 즉시부하 vs 조기/지연부하 × full-arch
4. 제로 캔틸레버·개수 최소화(4개 vs 5~6개) 전략·2026 컨센서스 갱신
5. full-arch 재건 생체역학(FEA·프레임워크 재료) — 단, in-vitro는 낮은 근거등급

**라우팅**: 생존·실패 → `implants/full-arch/`, 개수 결정 → `full-arch-fixed-four-vs-six-implants-overview`, FEA/생체역학 → `implants/full-arch/`(in-vitro 태깅), 보철 설계 → `implants/prosthodontics`.

**현황 (2026-10-07 시드 sweep + 코호트 sweep + 1·2차 ingest 완료)**: 
- **시드 sweep (RCT/SR/MA)**: 159편 검색 → dedup(seen 5·screened 1 제외, 153) → DOI 교차로 기보유 9편 제외 → 144편 topical 스크리닝(분대 4개 병렬) → **include 80** (OA:PMC 13) 큐 적립 + **exclude 64** screened-out(유지관리·점막염 중재·일반 임플란트 SR 등, `restore-screened`로 복구 가능).
- **코호트 sweep (2023~ Cohort, 2026-10-07)**: 120편 검색 → 20편 상세 확인 → **include 18** (OA:PMC 6: 42397653, 41839752, 42129020, 41826858, 41482737, 42668365) 큐 적립 + **exclude 2** screened-out(peri-implantitis 치료·case report).
- **1차 ingest 완료 (시드 sweep OA:PMC 13편)**: pellicer-chover-2013, cappare-2019, gracher-2021, fernandez-ruiz-2021, cattoni-2021, gaonkar-2021, rossi-2021, pera-2021, storelli-2021, bagnasco-2024, pozzi-2025, emam-2025, aboelez-2026 → `wiki/implants/full-arch/` + `sources/` 생성, qmd embed 완료.
- **2차 ingest 완료 (코호트 sweep OA:PMC 6편)**: kernen-gintaute-2026, uesugi-2026, alshahrani-2026, pelser-2026, fan-2026, acar-2026 → `wiki/implants/full-arch/` + `sources/` + index.md + git push + qmd update 완료, **qmd embed 백그라운드 진행 중**.
- **큐 현황**: all-on-x 총 92편 대기 (OA:PMC 13, OA:none 79). 잔여 PDF 확보(Unpaywall·저자 요청·RISS 등) 후 3차 ingest 예정.
- 기보유 all-on-x 관련 페이지: murat-2025, la-monaca-2022, pandey-2023, szabo-2022, uesugi-2024, baki-2025, cabbarova-2026, yaghmai-2025 등 (`index.md` 참조).

### bone-graft-material (동종골 · 이종골 · 합성골 / allograft · xenograft · alloplast)

이식재 *종류* 자체가 비교 축인 SR/MA. 3갈래 phrase 쿼리를 각각 돌려 합집합(MCP boolean 연산자 상한 20개라 한 줄로 못 합침 — 실측 24개에서 INVALID_QUERY):
```
A (동종골): (allograft[tiab] OR "freeze-dried bone"[tiab] OR FDBA[tiab] OR DFDBA[tiab] OR "allogeneic bone"[tiab]) AND (dental[tiab] OR alveolar[tiab] OR sinus[tiab] OR periodontal[tiab] OR intrabony[tiab] OR implant[tiab])
X (이종골): (xenograft[tiab] OR "deproteinized bovine"[tiab] OR "Bio-Oss"[tiab] OR "bovine bone"[tiab] OR "porcine bone"[tiab] OR DBBM[tiab]) AND (dental[tiab] OR alveolar[tiab] OR sinus[tiab] OR periodontal[tiab] OR intrabony[tiab] OR implant[tiab])
S (합성골): (alloplastic[tiab] OR "synthetic bone"[tiab] OR "tricalcium phosphate"[tiab] OR "biphasic calcium phosphate"[tiab] OR hydroxyapatite[tiab] OR "bioactive glass"[tiab]) AND ("bone graft"[tiab] OR "bone substitute"[tiab] OR "bone substitutes"[tiab]) AND (dental[tiab] OR alveolar[tiab] OR sinus[tiab] OR periodontal[tiab] OR implant[tiab])
ptyp: Systematic Review OR Meta-Analysis  (RCT까지 넣으면 A 303·X 582건 — 백필엔 과다)
```
노이즈: A는 `allograft`가 정형외과(인공관절·종양 재건·척추 유합)·신경 재건을 대량으로 끌어온다(80건 중 ~30건). `alveolar`가 "inferior alveolar nerve"로도 걸림. X는 "patient-derived xenograft"(암 모델)·peri-implantitis Cochrane이 섞임.

**라우팅**: 상악동 → `bone-regeneration/`(sinus), 발치와 보존 → `bone-regeneration/ridge-preservation/`, 골내낭 → periodontics 재생, 블록·GBR → `bone-regeneration/`.

**현황 (2026-10-21 시드 백필, SR/MA 전 기간)**: 합집합 151 → seen 1·기보유 PMID 5 제외 145 → DOI·제목 교차로 기보유 8 제외 → 상위 모델 제목 스크리닝 → **include 49** (OA:PMC 10) 큐 적립 + **88 screened-out** (exclude 74 무관 / borderline 14 보조제·술식 중심, `restore-screened`로 복구 가능).

### bone-graft-properties (골형성 · 골유도 · 골전도 / osteogenic · osteoinductive · osteoconductive)

이식재 *종류* 축(`bone-graft-material`)과 반대편 — **이식재의 생물학적 특성 축**이 비교 대상. 정의는 이미 기보유(misch-1993, zhao-2021, haugen-2026), 이 토픽은 그 정의를 **실증 근거**로 채운다(신생골 %, 잔존 이식재 %, 흡수·전환, bioactivity). 4 stem을 OR로 묶어 단일 쿼리로 관리:

```
(osteoinduct*[tiab] OR "bone morphogenetic protein"[tiab] OR BMP-2[tiab] OR BMP2[tiab] OR "demineralized bone matrix"[tiab])
OR (osteoconduct*[tiab] OR "bone conduction"[tiab] OR "osteoconductive potential"[tiab])
OR (osteogenic*[tiab] OR osteogenesis[tiab] OR "bone forming"[tiab] OR "bone-forming"[tiab] OR "bone regeneration capacity"[tiab])
OR (("bone graft"[tiab] OR "bone substitute"[tiab] OR "bone graft material"[tiab] OR allograft[tiab] OR xenograft[tiab] OR alloplast*[tiab]) AND (osteogenic*[tiab] OR osteoinduct*[tiab] OR osteoconduct*[tiab] OR "biologic propert"[tiab] OR "osteogenic potential"[tiab] OR "bone forming potential"[tiab]))
AND (dental[tiab] OR oral[tiab] OR alveolar[tiab] OR periodontal[tiab] OR maxillofacial[tiab] OR "bone graft"[tiab] OR "bone substitute"[tiab] OR "graft material"[tiab])
ptyp: Randomized Controlled Trial OR Systematic Review OR Meta-Analysis
```

stem별 실측(2026-10-22): osteoinduction 210 · osteoconduction 63 · osteogenesis 274 · material-properties 122 → 합집합 515.

**노이즈**: 맥락 항목에 `"bone graft"·"bone substitute"`가 들어가 있어 **정형외학(척추·장골·발목·종양)·뼈 대사·전신골** 논문이 대량 유입(제외 255건 중 124건이 그쪽). `alveolar`는 "inferior alveolar nerve"도 잡고, `osteoinduct* + BMP`는 치과 맥락 없는 세포실험을 끌어온다. 골유도 보조제(BMP·PRF·멜라토닌·MSC) 논문은 유효하지만 별도 축 후보 — 큐에서 Tier B로 두었다.

**라우팅**: 조직계측·잔존 이식재 → `bone-regeneration/`, 상악동 → `bone-regeneration/`(sinus), 치주 내낭 → periodontics 재생, 치아유래 이식재 → `bone-regeneration/`(ridge-preservation), 성장인자 → `bone-regeneration/` 보조제.

**현황 (2026-10-22 신규 토픽 백필, 전 기간)**: 합집합 515 → 기보유(PMID·DOI·제목) 15 제외 500 → seen·screened 17 제외 483 스크리닝 → 스크리너 include 217 / borderline 94 / exclude 172 → 상위 모델이 borderline 94건 초록 직접 확인 → **include 228** (OA:PMC 50: CC BY 33·CC BY-NC 6·CC BY-NC-ND 8·unknown 3) 큐 적립 + **255 screened-out**. 티어: A(특성 축 직접) 122 · B(골유도 보조) 50 · C(임플란트 표면) 6 · D(주변 맥락) 50. 상세 로그는 `logs/2026-10-22_surveillance-bone-graft-properties.md`.

---

### vasovagal-syncope (미주신경성 실신 · 치과 시술 중 실신)

```
("vasovagal syncope"[tiab] OR "vasovagal reaction"[tiab] OR "vasovagal reactions"[tiab] OR "vasovagal attack"[tiab] OR "neurocardiogenic syncope"[tiab] OR "neurally mediated syncope"[tiab] OR "reflex syncope"[tiab]) AND ("dental"[tiab] OR "dentistry"[tiab] OR "dentist"[tiab] OR "dentists"[tiab] OR "dental office"[tiab] OR "oral surgery"[tiab] OR "local anesthesia"[tiab] OR "local anaesthesia"[tiab] OR "local anesthetic"[tiab] OR "local anaesthetic"[tiab] OR "inferior alveolar nerve block"[tiab] OR "tooth extraction"[tiab] OR "third molar"[tiab] OR "periodontal"[tiab] OR "dental implant"[tiab])
ptyp: 비움 (empty)
```

**ptyp를 비우는 게 핵심** — 이 축은 RCT/SR/MA가 거의 없다. 치과 VVS 문헌은 증례·서술적 리뷰·전향 관찰이 대부분이라 ptyp(RCT/SR/MA/GUIDE)로 좁히면 78건 → **6건**으로 붕괴해 정작 임상에 쓸 수 있는 증례·기전 논문이 전부 사라진다(2026-10-23 실측).

**노이즈 주의**:
- 앵커를 `dent* OR oral`로 느슨하게 두면 산부인과·비뇨기과가 대거 유입된다 — 실측(2026-10-23): 그 느슨한 앵커 + ptyp 37건 중 **실제 치과 문헌은 2건**(나머지는 office hysteroscopy·prostate biopsy·breast biopsy·WALANT·"oral midodrine"). `oral[tiab]`은 **"oral midodrine"·"oral rehydration salts"** 까지 잡으므로 앵커로 부적합. `"dental"`·`"dentist"`·`"local anesthetic"` 등 완전형 phrase만 쓴다.
- VVS 코어(`vasovagal[tiab]` 단독)는 전 기간 **4,774건**(심장내과 중심) → 반드시 치과 앵커와 AND. 코어를 phrase로 좁힌 판은 78건(치과 앵커)으로 manageable.
- 같은 논문의 학회지 중복 게재(2017 ACC/AHA guideline이 Circulation·JACC·Heart Rhythm에 8건)가 흔하다 — **canonical 1건만** 큐에 넣고 나머지는 screened-out.

**주요 변수 축** (ingest 우선순위):
1. 치과 시술 중 VVS 발생률·위험인자(불안·공복·더위·주사 통증·이전 실신력)
2. 감별 — 아나필락시스(Jevon 2020) · LAST · 심장성 실신(Brugada·부정맥) · 저혈당
3. 반사 기전 — Bezold-Jarisch · 삼차신경-심장반사(TCR) · 구심성 C-섬유 — 치과 고유 축
4. 예방 — 체위(leg raise/leg fold) · 사전 진정·항불안 · 항무스카린제(glycopyrrolate/atropine) · 수액
5. 소아·청소년 VVS (치과 소아 진료 맥락)
6. 술자 준비도·응급 대응 훈련(발생률 설문 계열)

**라우팅**: `wiki/drug/systemic-disease/` (주) · 기전·감별은 `local-anesthesia/` · 오버뷰는 `wiki/overviews/` 후보.

**현황 (2026-10-23 시드 백필, 전 기간)**: 치과 앵커 78 + guideline 축 10 → 합집합 88 → 기보유(PMID 교차) 1 제외 → **include 26** (OA:PMC 15) + **62 screened-out** (부인과·비뇨기과·유방·혈관 시술 25, 준비도 설문·시뮬레이션 10, 중복 가이드라인 5, 기타). 상세는 `logs/2026-10-23_surveillance-vasovagal-syncope.md`.

### vasovagal-guideline (실신 감별의 상위 규범 — 가이드라인 축)

```
(vasovagal syncope 코어와 동일)   ← 치과 앵커 없이 코어만
ptyp: GUIDE
```

**목적**: 치과 VVS 페이지가 "반사성 실신"만 알고 **심장성 실신을 놓치는 것**을 막는 감별 축. 치과 앵커를 걸지 않는 유일한 VVS 토픽 — 근거가 치과에 없기 때문.

**노이즈**: GUIDE ptyp 덕에 10건 수준으로 깨끗하다. 다만 **동일 가이드라인의 학회지 재게재**가 대부분(2017 ACC/AHA가 8건) → canonical 1건(28280231 Circulation full)만 큐 적립.

**라우팅**: `wiki/drug/systemic-disease/` · 감별 오버뷰.

---

### resin-photoinitiator (광개시제 / photoinitiator · LED 스펙트럼 매칭)

```
("photoinitiator"[tiab] OR "photo-initiator"[tiab] OR "camphorquinone"[tiab] OR "CQ photoinitiator"[tiab] OR "acylphosphine oxide"[tiab] OR "Lucirin TPO"[tiab] OR "Ivocerin"[tiab] OR "BAPO"[tiab] OR "polywave"[tiab] OR "multi-peak LED"[tiab] OR "broadband LED"[tiab] OR "violet LED"[tiab]) AND ("dental composite"[tiab] OR "resin composite"[tiab] OR "composite resin"[tiab] OR "dental resin"[tiab] OR "light-curing"[tiab] OR "photopolymerization"[tiab])
ptyp: SR, MA, Review
```

**목적**: 광개시제(photoinitiator) 시스템 — CQ(camphorquinone, 468 nm)·TPO(380 nm)·Ivocerin/BAPO(380 nm) 흡수 스펙트럼, 단일-피크(single-peak) vs 다중-피크(polywave/multi-peak) LED 큐어링 램프의 개시 효율 차이, 라디칼(radical) 생성 기전, 공개시제(co-initiator, DMAEMA 등) 역할.

**커버리지 gap**: 기존 위키에 CQ·TPO 직접 비교 SR/narrative review 없음 (2026-10-24 확인). Ivocerin(Ivoclar)·BAPO는 리뷰급 문헌 0편.

**ptyp 선택 근거**: RCT는 광개시제 비교에 적합하지 않음(in-vitro 주도 영역) — SR+MA+Review(narrative)까지 포함. PubMed `Review[pt]` 필터로 노이즈 수용 가능 범위 예상.

**주요 변수 축**:
1. 광개시제 흡수 스펙트럼 vs LCU 방출 스펙트럼 매칭 효율
2. CQ 잔류 → 황변(yellowing)·생체적합성 문제
3. TPO/Ivocerin의 보충 또는 대체 임상 가능성
4. polywave LCU가 CQ 단독 재료에서 낭비가 없는지 효율 검증

**라우팅**: `wiki/resin/` + 오버뷰 후보 `resin-photoinitiator-led-spectrum-overview`.

---

### resin-polymerization-kinetics (중합 역학 / degree of conversion · depth of cure · oxygen inhibition)

```
("degree of conversion"[tiab] OR "monomer conversion"[tiab] OR "polymerization kinetics"[tiab] OR "gel point"[tiab] OR "vitrification"[tiab] OR "depth of cure"[tiab] OR "curing depth"[tiab] OR "oxygen inhibition"[tiab] OR "oxygen-inhibited layer"[tiab] OR "dark cure"[tiab] OR "dark reaction"[tiab] OR "preheating composite"[tiab] OR "pre-heating composite"[tiab] OR "warm composite"[tiab]) AND ("dental composite"[tiab] OR "resin composite"[tiab] OR "composite resin"[tiab] OR "dental material"[tiab] OR "resin-based composite"[tiab])
ptyp: SR, MA, Review
```

**목적**: 복합레진 중합의 물리화학적 원리 — 전환율(Degree of Conversion, DC) 측정법(FTIR·Raman)·결정 인자, 젤포인트(gel point)·유리화(vitrification) 전이, 산소억제층(oxygen inhibition layer) 두께·영향·제거법, 다크큐어(dark cure / dark reaction) kinetics, 예열(preheating)이 중합에 미치는 영향, 깊이별 DC 분포.

**커버리지 gap**: 기존 위키는 수축응력·DC 임상적 측면(tip-거리) 위주 — 중합 kinetics 자체를 다루는 SR/Review 없음 (2026-10-24 확인).

**ptyp 선택 근거**: in-vitro 원리 탐구 영역 — RCT 없고 SR+Review가 지배적.

**주요 변수 축**:
1. DC 측정법 비교 (FTIR vs Raman) 및 허용 기준(ISO ≥55–70%)
2. 젤포인트 이전(pre-gel) vs 이후(post-gel) 수축응력 분리
3. 산소억제층 두께·조성·제거 전략(mylar strip, glycerin, air-block)
4. 다크큐어 기여 비율 vs 광중합 기여 비율
5. 예열이 점도·DC·수축에 미치는 영향
6. 충전재(filler) 종류·함량이 광산란(scattering)·DC에 미치는 영향

**라우팅**: `wiki/resin/` + 오버뷰 후보 `resin-polymerization-kinetics-conversion-overview`.

---

### zirconia-occlusal-adjustment (지르코니아 교합조정 · chairside grinding / 연마 / glaze)

**목적**: 보철 장착 전 **교합조정(chairside adjustment)** 축 — 삭제(bur grinding)가 지르코니아의 상전이(t→m)·굽힘강도·색/투명도·대합치 마모에 미치는 영향, 조정 후 재연마·재유약의 필요성, **조정량(extent) 한계**, 그리고 워크플로·디자인이 조정 수요(접촉 오차·조정 시간)에 미치는 영향. `prostho`(일반 보철 재료)와 **다른 축**이다 — 저쪽은 재료 선택, 이쪽은 *배송 직전 개입*.

**stem A — 조정 어휘 직접** (state.json 본문):
```
(zirconia[tiab] OR "zirconium dioxide"[tiab] OR "zirconia ceramic"[tiab] OR "zirconium oxide"[tiab]) AND ("occlusal adjustment"[tiab] OR "occlusal adjustments"[tiab] OR "intraoral adjustment"[tiab] OR "intraoral grinding"[tiab] OR "selective grinding"[tiab] OR "occlusal correction"[tiab] OR "occlusal refinement"[tiab])
```

**stem B — 조정×결과 축** (백필 시 추가로 돌릴 것; state.json에는 A만 고정):
```
(zirconia[tiab] OR "zirconium dioxide"[tiab] OR "zirconia ceramic"[tiab] OR "zirconium oxide"[tiab] OR "Y-TZP"[tiab] OR "3Y-TZP"[tiab] OR "tetragonal zirconia"[tiab]) AND (grinding[tiab] OR ground[tiab] OR "adjustment"[tiab] OR "adjustments"[tiab] OR "adjusted"[tiab]) AND (polishing[tiab] OR polished[tiab] OR glazing[tiab] OR glazed[tiab] OR "phase transformation"[tiab] OR "flexural strength"[tiab] OR "surface roughness"[tiab] OR wear[tiab] OR monoclinic[tiab] OR "low-temperature degradation"[tiab])
```
**stem B는 날짜 창을 반드시 건다** — 전 기간이면 305+건. 2020–2026으로 자르면 147건(그중 A와 중복 아닌 것 126). 위키가 2019년 이전 코어(kosmac-1999·lawson-2014·ramos-2016·sarabi-2024)를 이미 보유하므로 **델타는 2020+**다.

**ptyp**: 없음(`[]`) — in vitro 기계시험이 지배적(시드 sweep 큐 114건 중 89건). RCT/SR/MA 필터는 코어를 놓친다.

**노이즈 주의**:
- `"adjustment"` 단독은 교정장치·보청기·정형외과까지 잡는다 → stem B의 polishing/glazing/phase/strength/wear AND 묶음이 방어선.
- **접착(bonding) 축이 최대 노이즈** — sandblasting·laser·primer·MDP가 "surface treatment"를 공유. 위키 `resin-bonding` 축과 중복이므로 abstract에서 "조정 후 표면"인지 "접착 전 처리"인지 확인.
- 기계가공(grinding force·laser cutting·소결 온도), 착색·shade 단독, 브라켓 접착, biofilm 단독, 비치과(THA·TBC) 제외.

**시드 sweep(2026-11-12)**: 합집합 197(A 68 + B 신규 126 + SR 보강 3) → 기보유 6 제외 → **include 114**(OA:PMC 44) + **exclude 77**. 티어 T1(조정→재료 결과) 61 · T2(마무리·연마) 34 · T3(조정량·접촉 정확도) 19. 결정적 갭은 SR+MA 2건(PMID 36634437 · 40435897). 상세 로그 `logs/2026-11-12_surveillance-zirconia-occlusal-adjustment.md`.

**라우팅**: `wiki/dental-materials/zirconia/` + 오버뷰 후보 `zirconia-adjustment-finishing-overview`.

### occlusal-efficiency (교합·저작 효율)

**목적**: 저작효율(masticatory efficiency/performance)을 **결과변수 또는 주제 자체**로 다루는 축 — ① 계측법·검증(chewing gum 2-color, gummy jelly, mixing ability, glucose, digital texture) ② 보철 결정인자(교합양식, 어태치먼트, 잔존악 형태, 교합접촉면적) ③ 중재(구강운동, 껌저작 훈련, biofeedback, 교합조정) ④ 인구집단 연결(허약·영양·인지). `zirconia-occlusal-adjustment`와 **다른 축** — 저쪽은 표면 마감이 *마모*에 미치는 영향, 이쪽은 *저작 기능*.

**stem A — 효율 어휘 직접** (state.json 본문):
```
("masticatory efficiency"[tiab] OR "masticatory performance"[tiab] OR "masticatory ability"[tiab] OR "chewing efficiency"[tiab] OR "chewing performance"[tiab] OR "chewing ability"[tiab] OR "food comminution"[tiab] OR "masticatory performance"[MeSH Terms])
```

**stem B — 교합 인자 축** (백필 시 추가; state.json에는 A만 고정):
```
("occlusal contact area"[tiab] OR "occlusal contacts"[tiab] OR "occlusal contact"[tiab] OR "occlusal scheme"[tiab] OR "occlusal design"[tiab] OR "food comminution"[tiab] OR "comminution"[tiab] OR "chewing cycles"[tiab]) AND (masticat*[tiab] OR chew*[tiab]) AND (dental[tiab] OR dentistry[tiab] OR prosthodont*[tiab] OR tooth[tiab] OR teeth[tiab] OR occlusal[tiab] OR implant*[tiab] OR denture*[tiab] OR crown*[tiab])
```
**치과 문맥 절이 필수** — 없으면 779건(식품 텍스처·동물 저작), 붙이면 619건. stem A에는 `2020:2026[edat]` + ptyp(RCT/SR/MA)를 걸고, stem B는 2005+ 전 기간(교합양식 literature는 2015–2019가 코어).

**ptyp**: 없음(`[]`) — 관찰·기기검증이 본체(시드 sweep 큐 194건 중 obs 135).

**노이즈 주의**:
- **인접 축이 최대 노이즈** — 영양·허약·QoL·인지 논문이 abstract에 "masticatory performance"를 부수적으로 쓴다. abstract 키워드로 승격하면 70건이 추가 유입되므로 **title 기준 CORE/OCC 판정**이 안전(이번 sweep: 341 → 194).
- 동물 저작·치아 마모 고고학(hominin, deer, macaque, microwear)은 BIOMECH/EXC 규칙으로 제거.
- FEA·파절·피로 논문은 "masticatory"가 배경일 뿐이므로 제외 — 그 축은 `zirconia-occlusal-adjustment`·`prostho` 담당.
- **glaze/polish × 저작효율 논문은 이 축에 없다**(530건 중 4건 전부 마모 실험) — 표면 마감을 저작효율로 정당화하려는 질문은 이 토픽으로 답할 수 없다.

**시드 sweep(2026-11-13)**: 합집합 539(A 152 + B 400 상한) → 기보유 13 · 중복 8 제외 → 스크리닝 530 → **include 194**(OA:PMC 64) + **exclude 323**(T3 인접 130 포함, 복구가능). 티어 T1(효율이 결과/주제) 157 · T2(교합 인자) 37. 앵커 후보 PMID 41793788(계측법 SR, 2026) · 34836460(구강운동 SR+MA, JDR). 상세 로그 `logs/2026-11-13_surveillance-occlusal-efficiency.md`.

**라우팅**: `wiki/prosthetic-materials/` 또는 신설 `wiki/occlusion/` + 오버뷰 후보 `masticatory-efficiency-assessment-overview`.

### zirconia-crown-function (지르코니아 크라운 × 교합·저작 기능)

**목적**: 지르코니아(크라운·단관) 관점에서 **저작기능을 결과변수로** 다룬 문헌 + 교합접촉 정확도·교합면 설계 축. `occlusal-efficiency`(기능 축)와 `zirconia-occlusal-adjustment`(표면 마감 축)의 교집합이 아니라, **재료가 기능에 미치는 영향**만 따로 본다.

**stem A — 저작효율 어휘 직접** (state.json 본문):
```
(zirconia[tiab] OR "zirconium dioxide"[tiab] OR "zirconium oxide"[tiab] OR "Y-TZP"[tiab] OR "monolithic zirconia"[tiab]) AND ("masticatory performance"[tiab] OR "masticatory efficiency"[tiab] OR "chewing efficiency"[tiab] OR "masticatory ability"[tiab] OR "chewing ability"[tiab] OR "food comminution"[tiab])
```

**stem B — 교합 인자 축** (백필 시 추가; state.json에는 A만 고정):
```
+zirconia 계열 AND ("occlusal contact"[tiab] OR "occlusal contacts"[tiab] OR "occlusal scheme"[tiab] OR "occlusal function"[tiab] OR "occlusal force"[tiab] OR "bite force"[tiab] OR "occlusal load"[tiab])
```

**규모 경고**: **stem A는 전 PubMed에서 12건뿐**(2026-11 기준). 이 축은 증분 sweep으로 운용할 토픽이 아니라 **한 번 백필하고 닫는 토픽**이다. stem B는 174건이지만 대부분 FEA·파절·마모 — 교합접촉 정확도/교합면 설계만 남기면 10건 안팎.

**ptyp**: 없음(`[]`).

**노이즈 주의**:
- stem B의 최대 노이즈는 **FEA·강도·마모**(stress, fracture, fatigue, roughness, wear, bond) — 전부 `zirconia-occlusal-adjustment`·`prostho` 담당.
- **지르코니아 임플란트(fixture)** 논문이 섞인다 — 크라운 축이면 제외.
- "masticatory"가 배경 문장에만 나오는 증례·VDO 리뷰는 T3로.

**시드 sweep(2026-11-13)**: 합집합 184(A 12 + B 174) → seen 13 · screened 11 제외 → 스크리닝 160 → **keep 15**(신규 8 + 기존 큐 7) + **screen-out 152**. T1(재료→저작기능 직접) 3 · T2(교합접촉 정확도) 10 · T3 2. 핵심 결론: **RCT로 저작효율을 1차 결과로 삼은 지르코니아 크라운 연구는 0건**. 상세 로그 `logs/2026-11-13_surveillance-zirconia-crown-function.md`.

**라우팅**: `wiki/dental-materials/zirconia/` + 오버뷰 후보 `zirconia-occlusal-contact-accuracy-overview` (저작효율 오버뷰와 **분리** — 합치면 "접촉 정확도 = 기능" 비약이 박힌다).

### alcohol-oral-surgery (음주 × 발치·임플란트·구강외과)

**목적**: 음주(에탄올)를 **노출 변수**로 두고 발치·임플란트·구강외과 결과(실패·주위염·골유착·출혈·감염·금단)를 다룬 문헌. 재료·용제로서의 "ethanol/polyvinyl alcohol"은 노이즈.

**stem A — 임플란트·치유 축** (state.json 본문 + AND):
```
("alcohol drinking"[tiab] OR "alcohol consumption"[tiab] OR alcoholism[tiab] OR "alcohol use"[tiab] OR ethanol[tiab] OR alcohol[tiab]) AND ("dental implant"[tiab] OR "dental implants"[tiab] OR osseointegration[tiab] OR "peri-implantitis"[tiab] OR "bone-implant interface"[tiab])
```

**stem B — 발치·안전 축** (백필 시 추가):
```
+("tooth extraction"[tiab] OR "tooth extractions"[tiab] OR "oral surgery"[tiab] OR "alveolar osteitis"[tiab] OR "dry socket"[tiab] OR osteomyelitis[tiab] OR "alcohol withdrawal"[tiab] OR "liver cirrhosis"[tiab])
```

**ptyp**: 없음(`[]`).

**노이즈 주의**:
- **"polyvinyl alcohol"(PVA)**, 에탄올을 **용제**로 쓰는 접착·소독 논문 — 스크리닝 1차 컷.
- 알코올 **소독제**(chlorhexidine+alcohol) 비교 연구 — 감염관리 축이지 음주 축이 아니다.
- 알코올성 간질환 자체의 병태생리(간섬유화 등) — 치과 결과변수가 없으면 제외.

**시드 sweep(2026-11-19)**: 광역 질의 4 + 정제 질의 6 → 고유 PMID ~400 → 후보 40편 초록 정독 → **keep 9**(그중 1편 `40489307`은 기존 인제스트 → 보강). 인제스트 8편. **핵심 결론**: ①신호는 "음주 여부"가 아니라 **과량**(전체 OR 0.87 vs 과량 2.78) ②주위염 OR 2.07(3편, I²=0.0) ③가역성 근거 1편(마우스, 술후 금주) ④간경변 출혈 0–8.9%·국소지혈 충분 ⑤**건성발치와는 공백** — 위험인자 문헌 36편이 음주를 측정하지 않음.

**라우팅**: `wiki/implants/survival/` (실패 OR) 또는 `wiki/oral-surgery/` (출혈·감염) + 오버뷰 `alcohol-extraction-implant-surgery-risk-overview`. **우선 점검**: 기존 `da-rocha-coelho-2021-evaluation-of-the-association`(알코올 null)과 `galarraga-vinueza-2025-peri-implant-disease-risk-factors`(주위염 OR 2.07)가 이미 있으므로, 신규 후보는 **용량 층화 여부**로 먼저 걸러라.


### orthodontic-retainer-wire (교정 고정식 유지장치 와이어)

**목적**: 고정식 유지장치 와이어의 종류·물성·실패·와이어 증후군·수리.

**쿼리** (state.json 본문과 동일):
```
("bonded retainer"[tiab] OR "bonded retainers"[tiab] OR "fixed retainer"[tiab] OR "fixed retainers"[tiab] OR "lingual retainer"[tiab] OR "lingual retainers"[tiab]) AND (wire*[tiab] OR multistrand*[tiab] OR "CAD/CAM"[tiab] OR "wire syndrome"[tiab])
```

**ptyp**: 없음(`[]`) — 와이어 물성은 대부분 in-vitro라 RCT·SR로 제한하면 빠진다.

**시드 sweep(2026-12-24)**: 인제스트 9편(전문 3·초록 6), 나머지 후보는 큐에 적립. **공백**: 끊어진 유지장치의 수리 대 교체를 비교한 연구를 찾지 못함.

**라우팅**: `wiki/orthodontics/` + 오버뷰 `orthodontic-fixed-retainer-wire-selection-overview`.
