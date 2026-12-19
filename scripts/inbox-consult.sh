#!/usr/bin/env bash
# 진료실 질문 인박스 야간 자문 (launchd 매일 23:00 KST — com.llmwiki.inbox-consult).
#
#   비공개 저장소 ezinternet/dentopedia-inbox 를 pull
#   → triage.py prepare  : status=new 질문에 태그·긴급도(응급 키워드 → 오늘)
#   → claude -p (clinical-consult) : 질문당 answers/drafts/Q-*.md (세 줄 답·근거등급·위키 링크)
#   → triage.py finalize : 초안 검증, status: draft 강제, _today.md·wiki-gaps 작성
#   → 인박스 저장소에 commit·push
#
# ⛔ 이 위키 저장소는 공개(GitHub Pages)다. 질문 원문·초안은 여기 한 줄도 쓰지 않는다.
#    부분/없음 질문의 보강 계획도 인박스 저장소 answers/wiki-gaps/ 에만 쓴다 — 원장이 주제만
#    골라 agenda/ 나 문헌 감시 큐로 옮긴다.
# ⛔ 회신은 여기서 하지 않는다. 원장이 status: approved 로 바꾼 파일만 reply.yml 이 보낸다.
#
# 전제: 터미널 `claude` CLI가 로그인돼 있어야 한다 (만료되면 로그에 "로그인 만료"가 찍히고
#       질문은 status=new 로 남아 다음 밤에 재시도된다). 인박스 push는 gh 자격증명(https).
#
# Install:    cp .claude/scripts/com.llmwiki.inbox-consult.plist ~/Library/LaunchAgents/
#             launchctl load -w ~/Library/LaunchAgents/com.llmwiki.inbox-consult.plist
# Stop it:    launchctl unload ~/Library/LaunchAgents/com.llmwiki.inbox-consult.plist
# Watch it:   tail -f .claude/scripts/inbox-consult.log
# Is it on?:  launchctl list | grep inbox-consult
#
#   bash scripts/inbox-consult.sh              # 실제 실행
#   INBOX_NO_PUSH=1 bash scripts/inbox-consult.sh
#   INBOX_DIR=/tmp/inbox-copy INBOX_NO_PUSH=1 bash scripts/inbox-consult.sh   # 복사본으로 시험

set -euo pipefail
export PATH="/opt/homebrew/bin:/Users/oracleneo/.local/bin:/usr/local/bin:/usr/bin:/bin"
WIKI_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
INBOX_DIR="${INBOX_DIR:-$HOME/dentopedia-inbox}"
INBOX_REMOTE="https://github.com/ezinternet/dentopedia-inbox.git"
LOG_FILE="$WIKI_DIR/.claude/scripts/inbox-consult.log"
MODEL="${INBOX_MODEL:-sonnet}"          # CLAUDE.md 모델 라우팅: chairside 자문 = Sonnet · high
EFFORT="${INBOX_EFFORT:-high}"
ts() { date '+%Y-%m-%d %H:%M:%S'; }

exec >> "$LOG_FILE" 2>&1
echo "[$(ts)] inbox-consult start (inbox=$INBOX_DIR model=$MODEL)"

if [ ! -d "$INBOX_DIR/.git" ]; then
  git clone -q "$INBOX_REMOTE" "$INBOX_DIR"
fi
cd "$INBOX_DIR"
if [ -z "${INBOX_NO_PUSH:-}" ]; then
  git pull -q --rebase --autostash
fi

N=$(python3 scripts/triage.py prepare)
echo "[$(ts)] 새 질문 ${N}건"
if [ "$N" = "0" ]; then
  echo "[$(ts)] 할 일 없음 — 종료"
  exit 0
fi

PROMPT=$(cat <<EOF
진료실 질문 인박스 야간 자문이다. 무인 실행이므로 질문하지 말고 끝까지 처리한다.

입력: $INBOX_DIR/state/pending.json 의 "pending" 배열 (질문은 이미 마스킹됨).
"sent_index"는 이미 회신한 질문 목록이다 — 같은 질문이면 frontmatter에 duplicate_of: <그 id> 를 적고
그 답과 일관되게 쓴다.

질문마다 clinical-consult 스킬 절차로 위키(QMD: qmd search / qmd vsearch, cwd $WIKI_DIR)에서
근거를 찾고, 아래 형식 그대로 $INBOX_DIR/answers/drafts/<id>.md 파일 하나를 쓴다.

---
id: <id>
tags: [<최대 2개: 술식 재료 약물 감염관리 환자설명 예방유지관리 장비기구 행정보험 기타 중에서>]
wiki_status: <있음|부분|없음>
evidence: <🟢|🟡|🟠|⚪>
status: draft
---
## 질문(마스킹)
<text_masked 그대로>
## 세 줄 답
1. <위생사가 바로 쓸 수 있는 한국어 한 문장>
2. ...
3. ...
## 근거
- [[<wiki/ 아래 경로, .md 없이. 예: overviews/xxx 또는 periodontics/yyy>]] (<등급>) — <한 줄 역할>
## 위생사에게 보낼 문장
<선택. 없으면 '-'>
## 위키 보강
<있음: '없음' / 부분: agenda 작업 명세 초안 (Goal·Input·Output·Done 4줄, 영어, 주제만) / 없음: PubMed 검색식 1줄 + 찾을 논문 유형>
## 원장 메모
<원장만 보는 메모: 가정한 것, 회색지대, 답을 바꿀 결정적 인자. 회신에 안 나감>

규칙 (어기면 안 됨):
- THE FOUR RULES. WebSearch/WebFetch 금지. 위키에 있는 논문으로만 답한다. 없으면 wiki_status: 없음,
  세 줄 답은 "위키에 근거 논문이 아직 없음 — 원장님 판단 필요" 취지로 쓰고 수치를 지어내지 않는다.
- wiki_status: 있음 = 종합 페이지가 이 질문에 직접 답함 / 부분 = 관련 페이지는 있으나 이 상황(나이·약물·부위)에
  딱 맞지 않음 / 없음 = 답할 근거 없음.
- 근거등급: 🟢 SR/MA·가이드라인 수준의 일관된 근거, 🟡 RCT·코호트 등 중간, 🟠 증례·전문가 의견·간접 근거, ⚪ 근거 없음.
- [[링크]]는 실제로 존재하는 $WIKI_DIR/wiki/ 아래 파일만. 확인 후 적는다.
- status 는 반드시 draft. approved/ sent/ 폴더와 inbox/·state/ 는 절대 건드리지 않는다.
- 환자·직원 이름, 차트번호, 연락처를 쓰지 않는다. 질문에 마스킹 기호(○○, ***)가 있으면 그대로 둔다.
- urgency 가 "오늘"인 질문은 세 줄 답 3번째 줄을 "오늘 진료 결정이면 원장님께 바로 확인" 취지로 쓴다.
- 이 위키 저장소($WIKI_DIR)의 파일은 읽기만 한다. 아무것도 쓰거나 커밋하지 않는다.
EOF
)

cd "$WIKI_DIR"
snap() { git -C "$WIKI_DIR" status --porcelain --untracked-files=all | sort; }
BEFORE=$(snap)
set +e
timeout 3600 claude -p "$PROMPT" \
  --model "$MODEL" --effort "$EFFORT" \
  --add-dir "$INBOX_DIR" \
  --permission-mode dontAsk \
  --allowedTools "Read Grep Glob Write Edit Skill Bash(qmd:*) Bash(ls:*) Bash(python3:*)" \
  --disallowedTools "WebSearch WebFetch Bash(git:*)" \
  --output-format text > "$INBOX_DIR/state/consult-last.txt"
RC=$?
set -e
echo "[$(ts)] claude exit=$RC"
if [ "$RC" != "0" ]; then
  # 출력은 인박스 저장소 state/(gitignore)에만 남긴다 — 이 로그는 공개 저장소 폴더 안에 있다.
  if grep -q "Failed to authenticate\|OAuth\|401" "$INBOX_DIR/state/consult-last.txt" 2>/dev/null; then
    echo "[$(ts)] ⛔ claude CLI 로그인 만료 — 터미널에서 'claude' 실행 후 /login. 질문은 status=new 로 남아 다음 밤에 재시도"
  else
    echo "[$(ts)] ⛔ claude 실패 — $INBOX_DIR/state/consult-last.txt 확인"
  fi
fi

# 실행 중에 위키 저장소에 새로 생긴 변경이 있으면 멈춘다 (질문이 공개 저장소로 새는 것 방지).
# 실행 전 스냅샷과 비교하므로 다른 세션이 이미 만들어 둔 변경에는 반응하지 않는다.
NEW=$(comm -13 <(echo "$BEFORE") <(snap))
if [ -n "$NEW" ]; then
  echo "[$(ts)] ⛔ 실행 중 위키 저장소에 변경 발생 — 인박스 push 중단, 수동 확인 필요:"
  echo "$NEW"
  exit 3
fi

cd "$INBOX_DIR"
python3 scripts/triage.py finalize
[ "$RC" = "0" ] && rm -f state/consult-last.txt

if [ -n "${INBOX_NO_PUSH:-}" ]; then
  echo "[$(ts)] INBOX_NO_PUSH — commit·push 생략"
  exit "$RC"
fi
git add inbox answers state
if ! git diff --cached --quiet; then
  git commit -q -m "answers: drafts $(date '+%Y-%m-%d')"
  git pull -q --rebase --autostash
  git push -q
fi
echo "[$(ts)] inbox-consult done"
exit "$RC"
