---
title: "마취가 듣는 원리 인터랙티브 — 제작 계획"
type: agenda
date: 2026-12-31
status: done
owner: 원장
priority:
tags: [local-anesthesia, staff-education, interactive, implementation-plan]
source_wiki:
  - wiki/local-anesthesia/becker-2012-local-anesthetics-pharmacological-considerations.md
---

# 마취가 듣는 원리 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 치아 자극 신호(장면 1)에서 신경막 속(장면 2)으로 확대해 마취 원리를 배우는 직원 교육용 HTML 하나를 만든다.

**Architecture:** 화면과 분리된 순수 계산 모델(`<script id="model">`)이 상태를 정하고, 두 SVG 장면은 그 상태를 그리기만 한다. 모델은 Node로 검사하고, 화면은 브라우저로 검사한다.

**Tech Stack:** HTML, CSS, SVG, 바닐라 JS. Node 내장 `node:test`. 외부 라이브러리 없음(기존 도구와 같은 Google Fonts만 사용).

**Spec:** [agenda/2026-12-31_local-anesthesia-how-it-works-interactive.md](2026-12-31_local-anesthesia-how-it-works-interactive.md)

## Global Constraints

- 작업 파일은 `interactives/_draft-2026-12-31_local-anesthesia-how-it-works.html`. 이 이름은 로컬 git 제외 대상이라 공개되지 않는다. 정식 이름은 Task 7에서만 쓴다.
- 밝은 배경 고정. `prefers-color-scheme: dark`, `data-theme="dark"`, 토글 금지.
- 폭 375px에서 가로 스크롤 없음. 버튼 높이 44px 이상. `prefers-reduced-motion` 준수.
- 용어는 한국어 (English, 약어). 화면의 주 표현은 "통과형/차단형".
- 용량, 약제 선택, 주사 방법, 성공률·실패율은 넣지 않는다.
- 숫자는 통과형 비율만 표시하고 "계산값" 표지를 붙인다. 차단 속도·신호 크기는 "개념 그림"으로 표시하고 숫자를 쓰지 않는다.
- 커밋은 파일마다 따로 하고, 데미안님이 배포를 승인한 뒤 Task 7에서 한다.

## Review Focus

1. 마취 버튼을 연달아 누름 → 경과가 처음으로 돌아가거나 빨라지지 않는다 (Task 1).
2. 마취가 퍼지는 중에 염증을 켬 → 신호가 튀지 않고 새 상태로 이어진다 (Task 1).
3. 탭을 숨겼다 돌아옴 → 경과가 한 번에 건너뛰지 않는다 (Task 1).
4. 확대되는 중에 다시 누르거나 처음으로를 누름 → 화면이 중간에 멈추지 않는다 (Task 5).
5. 움직임 줄이기 설정 → 움직임 없이도 결과와 문구를 모두 볼 수 있다 (Task 5).

## Files

| 파일 | 역할 |
|---|---|
| `interactives/_draft-2026-12-31_local-anesthesia-how-it-works.html` | 도구 본체 (Task 7에서 정식 이름으로 변경) |
| `scripts/test-anesthesia-model.mjs` | HTML에서 `#model`을 꺼내 검사 |
| `agenda/2026-12-31_local-anesthesia-how-it-works-interactive.md` | 완료 조건 표시 |

---

### Task 1: 계산 모델

**Files:** Create: 작업 HTML, `scripts/test-anesthesia-model.mjs`

**Interfaces — Produces:** 전역 `Model` 객체. 상태는 바꾸지 않고 새로 돌려준다.
- `State = {anesthetized:boolean, onset:number(0–1), pH:number(6.4–7.4), resistant:boolean}`
- `initial(): State`, `anesthetize(s): State`, `setInflamed(s, on:boolean): State`, `setPH(s, pH:number): State` (2026-12-31 변경: `setInflamed`는 `resistant`만 바꾸고 `setResistant`는 없앰. 아래 검사 코드는 최초안이며 현재 기준은 `scripts/test-anesthesia-model.mjs`)
- `tick(s, dtMs:number, speed:number): State` — 1배속 6초에 onset 1. 한 번에 반영하는 `dtMs`는 최대 100
- `freeFraction(pH:number): number`, `blocked(s): number`, `signal(s, kind:'cold'|'press'): number`, `reply(s, kind): string`

계산식 (개념 모델이므로 코드 주석에 "근거 수치 아님"을 적는다):

```js
freeFraction = 1 / (1 + 10 ** (7.9 - pH))
blocked      = onset * (freeFraction(pH) / freeFraction(7.4)) ** 0.25 * (resistant ? 0.75 : 1)
signal cold  = max(0, 1 - blocked / 0.9)
signal press = 1 - 0.65 * blocked
```

- [x] **Step 1: 실패하는 검사 작성.** `process.argv[2]`의 HTML에서 `<script id="model">` 본문을 꺼내 `vm`으로 실행한 뒤 아래를 확인한다.

```js
const M = Model, near = (a, b, e = 0.001) => assert.ok(Math.abs(a - b) < e, `${a} != ${b}`);
const run = (s, ms, sp = 1) => { for (let t = 0; t < ms; t += 50) s = M.tick(s, 50, sp); return s; };
const numb = run(M.anesthetize(M.initial()), 7000);

test('통과형 비율', () => { near(M.freeFraction(7.4), .240); near(M.freeFraction(7.0), .112); near(M.freeFraction(6.4), .031); });
test('마취 전에는 두 신호 모두 1', () => { near(M.signal(M.initial(), 'cold'), 1); near(M.signal(M.initial(), 'press'), 1); });
test('정상 조직: 통증 0, 압력 일부', () => { near(M.signal(numb, 'cold'), 0); near(M.signal(numb, 'press'), .35); });
test('퍼지는 동안 통증이 압력보다 먼저 준다', () => {
  const s = run(M.anesthetize(M.initial()), 3000);
  assert.ok(M.signal(s, 'cold') < M.signal(s, 'press'));
});
test('두 원인이 각각, 또 함께 통증을 남긴다', () => {
  const acid = M.signal(M.setPH(numb, 6.4), 'cold'), res = M.signal(M.setResistant(numb, true), 'cold');
  const both = M.signal(M.setInflamed(numb, true), 'cold');
  assert.ok(acid > 0.05 && res > 0.05 && both > acid && both > res && both < 1);
});
test('염증을 켜고 끄면 두 원인이 함께 바뀐다', () => {
  const on = M.setInflamed(M.initial(), true), off = M.setInflamed(on, false);
  assert.deepEqual([on.pH, on.resistant, off.pH, off.resistant], [6.4, true, 7.4, false]);
});
test('환자 반응 문구', () => {
  assert.equal(M.reply(M.initial(), 'cold'), '앗, 아파요!');
  assert.equal(M.reply(M.initial(), 'press'), '누르는 게 느껴져요');
  assert.equal(M.reply(numb, 'cold'), '아무 느낌 없어요');
  assert.equal(M.reply(numb, 'press'), '누르는 느낌은 나요');
  assert.equal(M.reply(M.setInflamed(numb, true), 'cold'), '아직 아파요');
});
test('연달아 마취해도 경과가 유지된다', () => {
  const s = run(M.anesthetize(M.initial()), 2000); assert.equal(M.anesthetize(s).onset, s.onset);
});
test('퍼지는 중 염증을 켜도 경과가 유지된다', () => {
  const s = run(M.anesthetize(M.initial()), 2000); assert.equal(M.setInflamed(s, true).onset, s.onset);
});
test('탭 복귀 때 건너뛰지 않는다', () => {
  const s = M.anesthetize(M.initial()); near(M.tick(s, 60000, 1).onset, M.tick(s, 100, 1).onset);
});
test('산성도는 범위를 벗어나지 않는다', () => { assert.equal(M.setPH(numb, 3).pH, 6.4); assert.equal(M.setPH(numb, 9).pH, 7.4); });
```

- [x] **Step 2: 실패 확인.** `node scripts/test-anesthesia-model.mjs interactives/_draft-2026-12-31_local-anesthesia-how-it-works.html` → FAIL (`#model` 없음)
- [x] **Step 3: `Model` 구현.** `reply`는 cold 신호가 0.05 미만이면 "아무 느낌 없어요", 마취 전이면 "앗, 아파요!", 그 밖에는 "아직 아파요". press는 `onset === 0` 여부로 두 문구를 가른다. cold도 `onset === 0`을 마취 전으로 본다.
- [x] **Step 4: 통과 확인.** 같은 명령 → `fail 0`

### Task 2: 장면 1 윤곽 시안 (데미안님 확인 지점)

**Files:** Modify: 작업 HTML

**Interfaces — Produces:** SVG `#scene1` (viewBox `0 0 828 775`), 경로 `#nervePain`, `#nervePress` (치아 → 뇌 방향), 그룹 `#tooth`, `#brain`, `#blockSite`

- [x] **Step 1:** `interactives/2026-12-16_mastication-muscles-movement.html`의 두개골·하악·치아 좌표를 가져온다. 데미안님이 비율을 승인한 v7 그림이며 근육과 설골은 뺀다. 원본 파일은 고치지 않는다.
- [x] **Step 2:** 하악 제1대구치 뿌리 → 하악관 → 하악공 → 난원공 → 뇌간 → 대뇌로 이어지는 신경 두 줄을 선으로만 그린다. `#blockSite`는 하악공 바로 위에 둔다. 주행은 교과서 지식으로 표시한다.
- [x] **Step 3:** 1280px와 375px 화면을 캡처한다. 하악관이 하악골 안에 있고 신경이 치아 뿌리에 닿는지 본다.
- [x] **Step 4: 멈추고 확인받는다.** 캡처를 보내고 "윤곽과 신경 주행이 실제와 맞나요?"라고 묻는다. 승인 전에는 Task 3을 시작하지 않는다.

### Task 3: 장면 1 채색과 신호

**Files:** Modify: 작업 HTML

**Interfaces**
- Consumes: `Model`, Task 2의 SVG id
- Produces: `App = {state, scene:1|2, speed, set(nextState), stimulate(kind)}`, `render1(state)`. 버튼 id `#btnCold #btnPress #btnNumb #btnInflame #btnReset`, 반응 문구 `#reply`(`aria-live="polite"`), 속도 `[data-speed="0.2|0.5|1"]`

- [x] **Step 1:** 저작근 v7의 색과 음영으로 채색한다. 통증 신경 `#c0392b`, 압력 신경 `#2f6fb0`. 색만으로 구분하지 않도록 이름표를 붙인다.
- [x] **Step 2:** `stimulate(kind)`는 해당 신경을 따라 점 6개를 보낸다. `#blockSite`를 지나는 점의 수는 `Math.round(6 * signal)`이고, 신호가 0.05 이상이면 최소 1개다. 나머지는 그 자리에서 사라진다. 첫 점이 도착할 시간에 `#reply`를 바꾼다.
- [x] **Step 3:** 마취·염증·처음으로·속도 버튼을 연결한다. `App.state`는 `Model` 함수로만 바꾼다.
- [x] **Step 4: 브라우저 확인.** 자극 2종 × 마취 전후 × 정상/염증 8가지에서 `#reply.textContent === Model.reply(App.state, kind)`이고 지나간 점의 수가 위 식과 같다. 콘솔 오류 0.

### Task 4: 장면 2 신경막 속

**Files:** Modify: 작업 HTML

**Interfaces**
- Consumes: `Model`, `App`
- Produces: SVG `#scene2` (viewBox `0 0 828 620`), `render2(state, dtMs)`, 조절기 `#phRange`(6.4–7.4, 0.1 간격), `#chkResistant`, 표시 `#freePct`, `#wave`

- [x] **Step 1:** 신경 밖, 막, 안을 가로 띠로 그리고 나트륨 통로 8개를 둔다. 저항성 통로는 그중 2개이며 색과 빗금, 이름표로 구분한다.
- [x] **Step 2:** 약 알갱이 40개를 그린다. 막 밖의 통과형 수는 `Math.round(40 * freeFraction(pH))`. 통과형만 막을 넘고, 안에서 차단형으로 바뀌어 통로 안쪽에 붙는다. 마취 전에는 알갱이가 없다.
- [x] **Step 3:** 막힌 통로 수는 `Math.round(8 * blocked(state))`이고 저항성 통로는 마지막에 막힌다. 열린 통로로만 나트륨이 들어온다. `#wave`의 높이는 통증 신호 크기를 따른다.
- [x] **Step 4:** `#phRange`와 `#chkResistant`를 `setPH`, `setResistant`에 연결한다. `#freePct`는 정수 %와 "계산값" 표지를 보인다. 화면에 "분자 수준의 모식도"라고 적는다.
- [x] **Step 5: 브라우저 확인.** pH 7.4, 7.0, 6.4에서 `#freePct`가 24%, 11%, 3%. 완전히 마취된 정상 상태는 통로 8개가 막히고 파형이 평평하다. 염증 상태는 통로 일부가 열려 있고 파형이 남는다. 콘솔 오류 0.

### Task 5: 확대 전환

**Files:** Modify: 작업 HTML

**Interfaces**
- Consumes: `App`, `render1`, `render2`
- Task 4의 임시 버튼 `#btnScene`과 `showScene()`을 이 Task의 전환으로 대체한다
- Produces: `App.go(scene:1|2): Promise<void>`, 버튼 `#btnZoom`, `#btnBack`

- [x] **Step 1:** `#blockSite` 또는 `#btnZoom`을 누르면 장면 1의 viewBox가 0.9초 동안 마취 부위로 좁혀지고 장면 2로 바뀐다. 복귀는 반대다. 전환 중 `go` 호출은 진행 중인 Promise를 돌려주고, 처음으로는 전환을 끝낸 뒤 장면 1의 처음 상태로 간다.
- [x] **Step 2:** 움직임 줄이기에서는 바로 전환하고, 마취는 onset 1로 바로 가며, 점과 알갱이는 마지막 모습만 보인다.
- [x] **Step 3: 브라우저 확인.** 장면 2에서 염증을 켜고 돌아오면 장면 1의 염증 버튼이 켜져 있고 찬 자극의 답이 "아직 아파요". 전환 중 버튼을 5번 눌러도 끝난 뒤 장면은 하나만 보인다. 움직임 줄이기에서 8가지 답이 Task 3과 같다.

### Task 6: 안내, 마무리 질문, 근거 표시

**Files:** Modify: 작업 HTML

**Interfaces**
- Consumes: `App`
- Produces: `#guide`(4단계, 건너뛰기), `#quiz`(3문항), `#evidence`

- [x] **Step 1: 안내 문구 (그대로 사용)**
  1. 치아에 찬 자극을 주고, 눌러도 보세요.
  2. 마취한 뒤 같은 자극을 다시 줘 보세요.
  3. 마취된 자리를 눌러 신경 속으로 들어가 보세요.
  4. 염증을 켜고 무엇이 달라지는지 보세요.

  각 단계는 그 동작을 하면 넘어간다.
- [x] **Step 2: 질문과 답 (그대로 사용).** "답 보기"를 누르면 답이 나오고 괄호의 상태가 재생된다.
  1. 안 아픈데 누르는 느낌이 나는 이유는? — 통증 신경이 압력 신경보다 마취약에 민감해서 먼저 막힙니다. 압력 신호는 일부 남을 수 있습니다. (장면 1, 정상, 마취 완료, 누르기)
  2. 약이 신경 안으로 들어가야 하는 이유는? — 통로는 안쪽에서 막힙니다. 통과형으로 막을 넘은 뒤 차단형으로 바뀌어야 합니다. (장면 2, 정상, 마취 진행)
  3. 염증이 심하면 덜 듣는 이유 두 가지는? — 마취약이 잘 듣지 않는 통로가 늘어난다고 봅니다. 또 염증 난 곳에 직접 주사하면 조직이 산성이라 통과형이 줄어듭니다. 둘 다 제시된 설명이며, 이 밖의 원인도 있습니다. (장면 2, 염증, 마취 완료)
- [x] **Step 3:** `#evidence`에 설계서의 Evidence 표를 옮기고 근거, 근거(가설), 계산값, 개념 그림, 교과서 지식 표지를 붙인다. Gandhi 2022는 "서론의 2차 인용"이라고 적는다.
- [x] **Step 4: 브라우저 확인.** 안내 1→4가 실제 동작으로 넘어가고 건너뛰기가 된다. 세 답의 재생 상태가 괄호와 같다. 화면 글자에서 `mg|성공률|실패율` 검색 결과 0건.

### Task 7: 마무리와 배포 (데미안님 확인 지점)

**Files:** Rename: 작업 HTML → `interactives/2026-12-31_local-anesthesia-how-it-works.html`. Modify: 설계서

- [x] **Step 1:** 주석 frontmatter를 넣는다: `type: interactive`, `category: drug`, `agenda:`는 설계서 경로, `source_wiki:`는 설계서와 같은 4개. `OPERATIONS.md` §7의 캐시 코드를 `PAGE_VERSION = '20261231-v1'`, `_VK = 'anesthesia_how_ver'`, `_HK = 'anesthesia_how_hidden'`으로 넣고 `llm-wiki cache-refresh` 주석을 붙인다.
- [x] **Step 2:** 모델 검사, 8가지 답, 확대·복귀를 1280px와 375px에서 다시 확인한다. 375px에서 `document.documentElement.scrollWidth <= 375`.
- [x] **Step 3: 멈추고 확인받는다.** 시안을 보여드리고 배포 여부를 묻는다.
- [x] **Step 4:** 승인되면 정식 이름으로 바꾸고 `python3 scripts/operations-lint.py`(ERRORS 0)와 `python3 scripts/pii-guard.py`(위반 0)를 돌린다. 설계서의 Done Criteria를 표시하고 `status: done`으로 바꾼다.
- [x] **Step 5:** 검사 스크립트, HTML, 설계서, 계획서를 각각 커밋하고 push한다. 배포된 페이지의 `PAGE_VERSION`이 `20261231-v1`인지 확인한다.
