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

듀엣 앱 메모리에 붙여넣을 지시문 3블록 (이 파일 아래). 리포 안에 생기는 산출물은 없다.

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

# Done Criteria

- [ ] 한국에서 듀엣을 쓸 수 있는지 확인 (공식 문서엔 "지원 국가"만 있고 목록 없음; EEA·영국·스위스 제외)
- [ ] 블록 A·B·C를 듀엣 메모리에 입력
- [ ] 듀엣이 dentopedia 페이지를 브라우저로 여는지 확인
- [ ] 듀엣이 GitHub 커밋 목록을 읽는지 확인 (블록 B 전제)
- [ ] 시험 질문 1 (위키에 있는 주제): "위키: 상악동 우연 발견 병변 CBCT에서 어떻게 해?" → dentopedia 링크가 붙고, 수치가 페이지와 일치
- [ ] 시험 질문 2 (위키에 없는 주제): "위키에 없음"으로 답하고 웹에서 가져와 채우지 않음 → Rule #1 준수 확인
- [ ] 첫 아침 브리핑에 "위키" 섹션이 3줄 이내로 들어옴

# Notes / Decisions

- 2026-12-19: 듀엣은 위키를 **생산**하는 도구가 아니라 **소비·알림** 레이어로만 쓴다. 쓰기(인제스트·커밋·감사)는 lint·pii-guard를 거치는 Claude Code에 남긴다.
- 2026-12-19: 환자 데이터·덴트웹 조회 결과·임플란트 추적 집계·사업 기획 문서는 듀엣에 넣지 않는다. 듀엣의 민감정보 분류기는 건강정보를 "동의 시 공유"로 둘 뿐이고, HIPAA·데이터 보관 기간은 공식 문서에 언급이 없다. 블록 A의 3번도 행동 지시일 뿐 시스템이 강제하지는 않는다.
- 미해결: 비공개 inbox-consult 리포의 "초안 대기" 알림(시나리오 4)은 듀엣 GitHub 연결 여부를 확인한 뒤 블록 D로 추가 검토.
- 미해결: 듀엣의 웹 브라우징이 블록 A의 2번(dentopedia 외 출처 금지)을 실제로 지키는지는 시험 질문 2로만 확인할 수 있다. 어기면 블록 C 사용을 중단한다.

# References

- [Introducing Claude Duet](https://claude.com/blog/claude-duet)
- [Claude Duet safety, privacy and security](https://claude.com/resources/articles/claude-duet-safety-privacy-and-security)
