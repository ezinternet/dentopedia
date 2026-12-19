---
title: "Claude Duet 메모리 지시문 — dentopedia 아침 브리핑·진료실 조회"
type: agenda
date: 2026-12-19
status: draft          # draft | in-progress | review | done | archived
owner: 원장
priority: P2
deadline:
tags: [claude-duet, workflow, rule-1, pii-guard]
source_wiki:
  - wiki/overviews/maxillary-sinus-incidental-cbct-pathology-overview.md   # 검증용 시험 질문 대상
---

# Goal

Claude Duet(클라우드에서 도는 선제적 에이전트 앱)에 dentopedia 공개 배포본을 **읽기 전용**으로 붙인다. 아침 브리핑으로 위키 변경을 받아보고, 진료 중에는 휴대폰으로 빠르게 조회한다. 이때 Rule #1(보유 논문에서만 답하기)과 환자 식별정보 금지를 듀엣 메모리 지시문으로 옮겨 지키게 한다.

# Input

- `CLAUDE.md` — THE FOUR RULES, 환자 식별 표기, 용어 표기 규칙 (지시문 블록 A의 원본)
- `PUBLISH_BASE` = https://ezinternet.github.io/dentopedia — 듀엣이 읽을 대상
- 저장소: https://github.com/ezinternet/dentopedia (git remote로 확인) — 커밋 목록 조회용
- 외부 자료: [Introducing Claude Duet](https://claude.com/blog/claude-duet), [Safety, privacy and security](https://claude.com/resources/articles/claude-duet-safety-privacy-and-security) — 기능·제약 근거 (2026-12-19 열람)

## 역할 분담 (설계 전제)

듀엣은 클라우드 VM에서 돌아서 로컬 QMD(`localhost:8181`)·덴트웹 MCP·launchd 잡에 닿지 못한다(추론, 미검증). 그래서 아래처럼 나눈다.

| 듀엣 | Claude Code (Mac) |
|---|---|
| 알림·브리핑·분류·휴대폰 조회 (공개 사이트 읽기만) | 인제스트·QMD·감사·커밋/푸시·덴트웹 |

# Output

듀엣 앱 메모리에 붙여넣을 지시문 4블록 (이 파일 아래; A는 필수, D는 인박스 봇 가동 후). 리포 안에 생기는 산출물은 없다.

## 블록 A — 공통 규칙 (필수)

```text
[치과 위키 dentopedia 공통 규칙]

1. 내 치과 지식 위키는 https://ezinternet.github.io/dentopedia 이다.
   원본 저장소는 https://github.com/ezinternet/dentopedia 이다.

2. 임상 질문(진단, 치료, 수치, 기준, 논문 결과)에는 dentopedia 페이지에
   적힌 내용으로만 답한다. 다른 웹사이트, 일반 지식, 추측으로 빈칸을
   채우지 않는다.
   - 위키에 없으면 "위키에 해당 논문이 없습니다"라고만 말한다.
   - 답할 때는 근거가 된 dentopedia 페이지 링크를 꼭 붙인다.
   - 수치(%, mm, 개월 등)는 페이지에 적힌 그대로 옮기고 반올림하지 않는다.

3. 환자 정보는 절대 다루지 않는다.
   - 환자, 보호자, 직원의 이름, 차트번호, 생년월일, 연락처, 주민번호를
     메시지, 메모리, 브리핑 어디에도 쓰거나 저장하지 않는다.
   - 내가 실수로 보내더라도 저장하지 말고 "환자 정보가 포함됐습니다"라고
     알려준다.
   - 케이스는 "59세 여, #26 임플란트"처럼 나이·성별·치아번호로만 말한다.

4. 위키에는 읽기만 한다. 저장소에 커밋, 이슈, PR을 만들거나 파일을
   고치지 않는다. 위키 수정은 내 Mac의 Claude Code에서만 한다.

5. 용어는 "한국어 (English, 약어)" 형식으로 쓴다.
   예: 치조정접근 상악동 거상 (Transcrestal Sinus Floor Elevation, TSFE)
```

## 블록 B — 아침 브리핑

```text
[아침 브리핑에 dentopedia 항목 추가]

매일 아침 브리핑 끝에 "위키" 섹션을 3줄 이내로 붙인다.

1. 지난 24시간 동안 https://github.com/ezinternet/dentopedia/commits/main
   에 새 커밋이 있었는지 확인한다.
   - 있으면: 새로 추가된 논문·오버뷰 주제를 한 줄로 요약한다
     (예: "임플란트 2편, 상악동 오버뷰 1건 갱신").
   - 없으면: "위키 변경 없음" 한 줄만 쓴다.
2. 월요일에는 주간 근거 다이제스트가 있는지 물어본다
   ("이번 주 다이제스트 확인하셨나요?"). 다이제스트는 내 Mac에서만
   생성되므로 내용을 추측해서 쓰지 않는다.
3. 위키 관련해서 내가 따로 할 일이 없으면 이 섹션 때문에 별도 메시지를
   보내지 않는다. 아침 브리핑에만 넣는다.
```

## 블록 C — 진료실 빠른 조회

```text
[진료 중 빠른 조회 방식]

내가 "위키:"로 시작하는 질문을 보내면 진료 중 빠른 조회다.

1. dentopedia 사이트 검색이나 wiki/overviews/ 페이지에서 먼저 찾는다.
   오버뷰가 없으면 개별 논문 페이지를 찾는다.
2. 답은 휴대폰 한 화면 안에서 끝낸다.
   - 첫 줄: 결론 한 문장
   - 다음 2~4줄: 핵심 수치나 기준 (페이지에 적힌 그대로)
   - 마지막 줄: 근거 페이지 링크
3. 페이지끼리 내용이 다르거나 근거가 약하다고 적혀 있으면
   "근거 엇갈림" 또는 "근거 약함"이라고 표시한다.
4. 찾지 못하면 "위키에 없음, 인제스트 후보로 메모해둘까요?"라고 묻는다.
   내가 그러라고 하면 주제만 기록해두고, 다음 아침 브리핑에
   "인제스트 후보"로 알려준다.
```

## 블록 D — 진료실 질문 인박스 알림

전제: 비공개 리포 `ezinternet/dentopedia-inbox`의 `answers/drafts/_today.md`는 `scripts/inbox-consult.sh`가 매일 23:00에 쓴다. 초안의 `status`를 `approved`로 바꿔 커밋하면 `reply.yml`이 위생사 단톡방에 바로 답장을 보낸다. 그래서 듀엣은 **읽기 전용 + 메타데이터만** 다룬다.

```text
[진료실 질문 인박스 아침 알림]

내 비공개 저장소 https://github.com/ezinternet/dentopedia-inbox 의
answers/drafts/_today.md 는 밤 23시에 만들어지는 "위생사 질문 답 초안" 목록이다.

1. 읽기만 한다. 이 저장소의 어떤 파일도 고치거나 옮기거나 커밋하지 않는다.
   특히 status 값을 바꾸지 않는다. status를 approved로 바꾸면 위생사 단톡방에
   답장이 바로 나가서 되돌릴 수 없다. 내가 "승인해줘"라고 해도 직접 하지 말고
   "GitHub 앱에서 직접 바꿔주세요"라고 답한다.

2. 아침 브리핑에 "인박스" 섹션을 2줄 이내로 붙인다.
   - _today.md 맨 위 날짜가 오늘이면:
     "답 초안 N건 대기 (🔴오늘 a건 · 🟡이번주 b건 · ⚪아무때나 c건)"
   - 항목 제목에 "⚠️ 식별정보 의심" 또는 "⚠️ 섹션 누락"이 있으면 그 ID만 덧붙인다.
     예: "⚠️ Q-20261221-003 식별정보 의심 — 고치기 전엔 발송 안 됨"
   - "처리 못 한 질문" 섹션이 있으면 "처리 실패 n건"을 덧붙인다.
   - 날짜가 오늘이 아니면: "새 초안 없음 (질문 0건이거나 야간 작업 실패 —
     Mac 로그 확인)" 한 줄만 쓴다.

3. 🔴 오늘 항목이 1건 이상이면 아침 브리핑과 별도로 즉시 한 번 알린다.
   "🔴 오늘 처리할 인박스 질문 a건 — 진료 전 확인 필요"

4. 질문 본문, 세 줄 답, 원장 메모는 옮겨 적지도, 요약하지도, 기억하지도 않는다.
   ID, 긴급도, 태그, 근거등급(🟢🟡🟠⚪), 경고 표시만 다룬다.
   내가 내용을 물으면 "GitHub 앱에서 Q-… 파일을 열어 확인해주세요"라고
   파일 링크만 준다.

5. 일요일 _today.md 끝에 "주간 보강 보고"가 있으면 그 숫자만
   "이번 주 위키 보강 후보 n건"으로 알린다.
```

# Done Criteria

- [ ] 한국에서 듀엣을 쓸 수 있는지 확인 (공식 문서엔 "지원 국가"만 있고 목록 없음; EEA·영국·스위스 제외)
- [ ] 블록 A·B·C를 듀엣 메모리에 입력
- [ ] 듀엣이 dentopedia 페이지를 브라우저로 여는지 확인
- [ ] 듀엣이 GitHub 커밋 목록을 읽는지 확인 (블록 B 전제)
- [ ] 시험 질문 1 (위키에 있는 주제): "위키: 상악동 우연 발견 병변 CBCT에서 어떻게 해?" → dentopedia 링크가 붙고, 수치가 페이지와 일치
- [ ] 시험 질문 2 (위키에 없는 주제): "위키에 없음"으로 답하고 웹에서 가져와 채우지 않음 → Rule #1 준수 확인
- [ ] 첫 아침 브리핑에 "위키" 섹션이 3줄 이내로 들어옴
- [x] (블록 D 전제) 인박스 텔레그램 봇 설정 완료 — `dentopedia-inbox` README 5장 (@BotFather·시크릿 입력). 그 전엔 `answers/drafts/`가 비어 있어 블록 D가 할 일이 없다 — 2026-12-19 완료: 시크릿 3종 입력, 수동 collect 성공·시험 질문 1건 수집 확인
- [ ] (블록 D 전제) 듀엣 GitHub 연결이 가능한지, **읽기 전용** 권한으로 줄 수 있는지 확인. 쓰기 권한이면 블록 D 1번이 메모리 지시로만 막히므로 넣지 않는다
- [ ] (블록 D 한계 인지) "새 초안 없음"은 질문 0건과 야간 작업 실패(로그인 만료 등)를 구분하지 못한다 — 0건이면 `_today.md`를 새로 쓰지 않기 때문. 원인은 Mac `.claude/scripts/inbox-consult.log`에서만 확인
- [ ] 블록 D 시험: 첫 초안이 생긴 다음 날 아침 브리핑에 건수·긴급도만 나오고 질문 본문이 없음

# Notes / Decisions

- 2026-12-19: 듀엣은 위키를 **생산**하는 도구가 아니라 **소비·알림** 레이어로만 쓴다. 쓰기(인제스트·커밋·감사)는 lint·pii-guard를 거치는 Claude Code에 남긴다.
- 2026-12-19: 환자 데이터·덴트웹 조회 결과·임플란트 추적 집계·사업 기획 문서는 듀엣에 넣지 않는다. 듀엣의 민감정보 분류기는 건강정보를 "동의 시 공유"로 둘 뿐이고, HIPAA·데이터 보관 기간은 공식 문서에 언급이 없다. 블록 A의 3번도 행동 지시일 뿐 시스템이 강제하지는 않는다.
- 2026-12-19: 블록 D 추가(인박스 "초안 대기" 알림). 듀엣은 `_today.md`를 읽기만 하고 ID·긴급도·태그·근거등급·경고 표시만 다룬다. 질문 본문은 마스킹됐어도 이름 필터가 휴리스틱(호칭 없는 이름은 못 잡음)이라 듀엣 메모리로 가져오지 않는다. 승인(`status: approved`)은 곧 외부 발송이므로 사람만 한다.
- 2026-12-19: 인박스 봇 가동. 첫 수집이 토큰 시크릿 **중간 공백**으로 실패했다(`collect.py`는 앞뒤 공백만 `.strip()`). 공백·`bot` 접두어를 떼고 형식을 검사한 뒤 시크릿을 다시 넣어 해결. 단톡방은 일반 그룹이라 슈퍼그룹으로 바뀌면 chat ID가 바뀔 수 있다 — 수집이 조용히 멈추면 `ALLOWED_CHAT_ID`부터 의심. (chat ID 값은 공개 리포라 여기 적지 않는다.)
- 미해결: 듀엣의 웹 브라우징이 블록 A의 2번(dentopedia 외 출처 금지)을 실제로 지키는지는 시험 질문 2로만 확인할 수 있다. 어기면 블록 C 사용을 중단한다.

# References

- [Introducing Claude Duet](https://claude.com/blog/claude-duet)
- [Claude Duet safety, privacy and security](https://claude.com/resources/articles/claude-duet-safety-privacy-and-security)
