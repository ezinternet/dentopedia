# Daily Audit — 29 audits

> Split out of `CLAUDE.md` on 2026-07-17 to keep that file lean. `CLAUDE.md` keeps only the invariant (*signal, not gate*) and the entry-point command; the per-audit reference lives here. Open this file when adding/changing an audit or interpreting a log in `logs/`.

A single entry-point runs all 29 audits and writes their logs to `logs/`:

```bash
python3 scripts/daily-audit.py
```

> Runtime note: it looks hung for ~15 min on `ingest-rationale-lint`. Needs Homebrew python3 (3.10+) on PATH or 4 scripts crash on PEP604 hints.

---

## The 29 audits — 4 hard guards + 1 rationale (errors block) + 24 signals

| Audit | Type | Purpose |
|---|---|---|
| `lint.py` | error | **두 범위를 돈다.** ①**빌드 안전성 — `wiki/` 전체, 예외 없음**: frontmatter 최상위 키 중복 + YAML 파싱. ②**논문 필드 — `SKIP_DIRS` 제외**: 필수 필드·근거등급 vocab·아티팩트 경로 쌍. 이 분리는 2026-08-25 사고의 산물이다 — `wiki/overviews/patient-safety-culture-dentistry-overview.md`에 `date:`가 두 번 들어가 GitHub Pages 배포가 하루 넘게 실패했는데, **키 중복 검사는 그때도 이미 있었고 `overviews`가 `SKIP_DIRS`에 있어 스캔되지 않았을 뿐이다.** 검사가 있어도 안 도는 곳에 있으면 없는 것과 같다: 로컬 감사 21개·CI Wiki Lint 전부 초록불인 채 공개 배포만 조용히 깨졌다. 범위를 배포와 일치시킨 근거는 워크플로가 `cp -r wiki/.`로 **`wiki/` 전부**를 Quartz content로 넣는다는 것 — 검사 범위 ≠ 빌드 범위이면 같은 사고가 반복된다. 실측 구멍 304개 파일(overviews 277·evidence-appraisal 15·_lint 9·_meta 1·wiki/index.md·category-map). 키 중복을 **문자열 파싱으로** 따로 보는 이유: PyYAML `safe_load`는 중복 키에서 마지막 값을 조용히 채택해 절대 안 잡고, Quartz의 js-yaml만 `duplicated mapping key`로 빌드를 exit 1로 죽인다 — 즉 로컬 YAML 검사로는 원리상 검출 불가능하다 |
| `operations-lint.py` | error | OPS files (agenda/slides/interactives) cross-link chain. **+ frontmatter 인라인 주석 처리**(2026-09-03): `parse_frontmatter`가 스칼라 값에서 ` #` 이후를 잘라낸다. 이 결함은 **양방향**이었다 — `source_wiki: []  # 의도적 공란`은 값이 `"[]"`가 아니게 되어 `field_is_nonempty()`가 True를 돌려주고 **ORPHAN 검사를 거짓 통과**했고(리포에서 유일한 해당 파일이 하필 7주째 draft이던 브릿지 agenda였다), 반대로 `status: draft  # draft | in-progress | …`는 **거짓 error**를 냈다 — `agenda/_template.md`를 OPERATIONS.md §4가 시킨 대로 `cp`하면 그대로 복사되는데 템플릿 자신은 `EXEMPT_FILES`라 검사되지 않아 아무도 몰랐다. 값 **비교** 시점이 아니라 값을 **만드는** 시점의 문제라 파서에서 고친다. 따옴표 안의 `#`는 주석이 아니고(이스케이프 처리 포함), 리스트 블록에는 적용하지 않는다 — 여러 줄을 이어붙인 값에서 `\n#`을 주석 시작으로 오인하기 때문. **+ §7 라이트 고정** (2026-08-31 추가): `interactives/*.html`에 `prefers-color-scheme: dark` / `[data-theme="dark"]`가 있으면 error. 이 규칙은 네 차례 지적되고 `OPERATIONS.md` §7에 hard rule로 박혀 있었는데도 **기계 판독 고리가 없어** 2026-08-31 `2026-08-31_it-stability-clinical-tool.html`이 미디어쿼리 다크 + `[data-theme]` + 토글 버튼을 다 갖고 태어났다 — 당시 감사 22개 중 operations-lint는 frontmatter만, interactive-staleness는 `source_wiki` 날짜만 보고 있었다. **signal이 아니라 error인 이유**: signal-not-gate는 *판단이 개입하는* 감사(인제스트 압력·종합 백로그)를 겨눈 원칙이고, 이건 리터럴 CSS 토큰 두 개의 결정론적 존재 검사라 오탐이 원리상 없고 고치는 데 판단이 필요 없다 — `lint.py`(YAML 구조)와 같은 부류다. 도입 시점 실측 87개 중 위반 0이라 block이 오늘 아무것도 막지 않는다. **`EXEMPT_FILES`(자동생성 대시보드)에도 이 검사만은 적용한다** — 생성기가 다크 CSS를 뱉기 시작하면 진료실 화면에서는 똑같이 다크이고, 고칠 곳이 파일이 아니라 생성기일 뿐이다 |
| `orphan-check.py` | error | PDFs ↔ sources 1:1 matching. **+ DANGLING pdf_path (2026-12-20, non-blocking 경고)**: stem 집합 비교는 `external` 인제스트를 통째로 면제해서, `pdf_path`를 갖고 있는데 파일이 사라진 페이지가 "1:1 match" 초록불 아래 숨어 있었다(발견 당일 13건 + 경로 오기 3건). 각 source의 `pdf_path:`를 직접 따라가 없는 파일을 나열한다 — 초록 전용(`pubmed-abstract`/`full_text: false`)은 제외. exit 코드를 바꾸지 않는 이유: 잃어버린 PDF는 로컬에서 복구 못 하는 경우가 많고, 이걸로 모든 인제스트·감사를 막으면 우회만 학습된다(signal, not gate) |
| `pii-guard.py` | error | 환자·직원 식별정보가 공개 리포에 들어가는 것을 막는다. **이 리포의 유일한 비가역 실패 모드** — 배포 실패도 틀린 수치도 되돌릴 수 있지만, 커밋된 PII는 git 히스토리·Pages 캐시·검색 색인에 남아 되돌릴 수 없다. **왜 error인가**: signal-not-gate는 *판단이 개입하는* 감사를 겨눈 원칙이고 이건 결정론적 정규식 검사다 (`operations-lint` §7·`lint.py`와 같은 부류). 도입 시점 실측 위반 **0건**(추적 파일 11,563개 전수)이라 block이 오늘 아무것도 막지 않는다 — §7이 위반 0에서 error가 된 것과 같은 논리. **스캔 범위는 디렉터리 목록이 아니라 `git ls-files`다**: 위협은 "공개 리포에 커밋되는 것"이고 추적 집합이 정확히 그것이다. 디렉터리 목록으로 잡으면 새 폴더마다 조용히 사각지대가 생긴다 — `lint.py`의 `SKIP_DIRS`가 2026-08-25에 만든 그 구멍이다. **오탐 억제 3겹**: ①경계 lookaround(초안 grep 히트가 **전부 DOI**였다 — `cn112144-20230915`가 주민번호형에, `s15010-025-02568`이 휴대폰형에 걸린다) ②URL·DOI·PMID·PMCID·ISBN 마스킹 ③주민번호 **체크섬** — 통과해야 ERROR, 모양만 맞으면 WARN(`기간 202001-20240 12`처럼 붙여 쓴 날짜범위(문서에서는 매치를 피해 띄어 씀)가 모양에 걸리므로 이 계층 없이는 block이 오탐으로 터진다). **이메일은 임상 디렉터리에서만 본다** — `sources/` 15개 파일의 교신저자 주소는 학술지에 이미 공개된 연락처이고 패턴으로는 환자 이메일과 구분이 불가능해 위치로만 갈린다. `.githooks/pre-commit`과 두 겹: 감사는 사후이고 PII는 커밋되면 이미 늦다. 예외는 `scripts/pii-allowlist.txt`에 **사유와 함께**만 |
| `synthesis-backlog.py` | signal | sources/ not referenced by any overview, stale ≥30d |
| `ingest-rationale-lint.py` | error (post-cutoff only) | `## Why Ingested` on sources ingested ≥ 2026-05-27 |
| `category-overflow.py` | signal | wiki categories with ≥5 unsynthesized papers → overview candidates |
| `overview-thesis-staleness.py` | signal | overview의 git log를 wikilink-only vs thesis edit으로 분류해 진짜 stale overview 식별 (mtime은 wikilink-only ingest로 갱신돼 부정확) |
| `overview-coverage-lint.py` | signal | overview 본문 cov% (linked paper 중 본문 author·year로 인용된 비율) — 낮으면 thesis 분기·표·결정 트리에 paper 반영 안 됨 |
| `output-coverage-lint.py` | signal | synthesis-backlog의 **출력 방향 거울**: overview가 downstream 산출물(`slides/`·`interactives/`·lectures)로 꺼내 쓰였나 (Express leg) |
| `recall-coverage-lint.py` | signal | overview 중 `recall/{stem}.json` 리콜 스펙이 없는 것 = **기억 백로그** (retention 축, output-coverage와 짝). forward-only — 신규 overview 저작 시 3문항 동반, 소급 백필 없음. **D4(2026-08-27) 추가**: `_state.json` 기반 인출 활성도 신호 — `last_graded`/`days_since`(14일 초과→WARN), `graded_30d`, `never_graded`, `box≥2 비율`. 스펙 존재만으로는 "스펙 있는데 루프 죽음" 패턴이 초록불 통과하는 문제를 해소 |
| `doi-duplicate-check.py` | signal | 동일 DOI·다른 stem 검출 + 제목 정규화 fallback(한쪽 DOI 비거나 불일치라 DOI로 못 잡는 동일논문) — orphan-check가 못 잡는 cross-stem 중복 가시화 |
| `supersession-audit.py` | signal | `superseded_by` 깨진 링크 + 필드↔본문 배너 sync + decay 후보(sr+ma/sr/rct 중 5년↑ 미대체) — living-document 갱신을 신호화. **decay 억제 3겹**(2026-09-03 추가): 원판은 후보 308건을 통째로 뱉었고, 이는 deviation-audit이 334건에서 죽었던 상태와 같다 — *억제되지 않는 신호는 끌 수 없고, 끌 수 없는 신호는 노이즈가 된다.* ①**중심성 하한**(`--decay-inbound-min`, 기본 10) — 아무도 위키링크를 걸지 않는 오래된 고근거는 검증 우선순위가 아니다(실측 308건 중 248건). ②**카테고리당 상위 N**(기본 3) — 실제 갱신은 논문 단위가 아니라 **클러스터 단위**로 일어난다(2026-05-31 triage 실측: ARP SR+MA 한 편이 여러 편을 동시에 supersede하고 overview도 함께 refresh한다). ③**검토 대장**(`logs/decay-reviewed.md`) — decay는 *갱신 대상*이 아니라 *여전히 current인지 **검증** 대상*이라, 판정이 "아직 유효"면 **페이지에 아무 변화가 남지 않아** 다음날 같은 후보가 다시 뜬다. 판정 노동이 증발하는 구조로 `relation-negatives.md`가 논쟁 레이더에 대해 푼 문제와 같다. 2026-06-21에 고중심성 후보를 전수 검토한 적이 있으나 **기계 판독 기록이 남지 않아**(2026-09-03 확인: `logs/`·git 어디에도 없음) 그 노동이 억제에 반영되지 못했다. 억제는 **기한부**(`--decay-review-window`, 기본 365일) — decay 판정을 뒤집는 것은 페이지 변경이 아니라 **바깥 문헌의 등장**이라 문장 해시가 아니라 시간이 옳은 재개 조건이다. 기록은 `scripts/log-decay-review.py`. 실측 308 → **검증대상 38**. 억제는 **뮤트가 아니라 이동** — 제외분도 사유별·카테고리별로 계속 세어 출력한다. **transitivity 검사(A→B, B→C면 A는 C를 가리켜야 한다)는 `full`에만 타당하다** — `partial`은 축(axis)별로 일어나 합성되지 않으므로, C가 B에게서 넘겨받은 축이 B가 A에게서 넘겨받은 축과 다르면 A의 포인터는 B에 남는 게 맞다. 그 판단을 내렸으면 A에 `supersession_chain: intentional`(필드 정의는 `INGEST.md`)을 달고 **이유는 배너에 적는다**; 감사는 그 행을 `chain stale`에서 빼되 `chain intentional (선언)`로 따로 세어 체인 tail까지 계속 출력한다(뮤트가 아니라 이동). 실사례: `avila-ortiz-2014`(2026-08-15) |
| `relations-audit.py` | signal | `relations:` typed edge target 실존·vocab 검증 + 타입 분포 + typed-edge JSON export(Quartz/custom 렌더용). **+ `CIRCULAR reinforces`**(별도 집계, issues에 미합산): 파생문서가 자기 원료를 "독립 확인"한다는 주장 — overview→구성논문(C1)·논문→자기를 재료로 쓴 overview(C2). `reinforces`의 정의가 *독립적* 확인이므로 순환이다. 2026-07-17 실측 152건(=전체 reinforces의 13.3%), 30건 표본의 독립 추정(~115건)과 수렴. 신호일 뿐 — overview가 교차 독해로 구성논문을 한정하면 진짜 `refines`이고, 단순 재서술이면 엣지를 빼도 멤버십은 안 사라진다(대상 227/227이 본문 wikilink로도 존재) |
| `link-integrity.py` | signal | 본문 `[[wikilink]]` 깨짐 + index.md 양방향 커버리지 + **경로형 링크의 경로 정확도** (Astro-Han lint 개념 차용). 세 번째 검사는 2026-08-27 신설 — 깨짐 검사(`link_to_stem`)는 `[[cat/sub/stem]]`에서 **경로를 버리고 stem만** resolve하므로, 폴더 경로가 틀려도 "깨짐 0"으로 통과시킨다. 그런데 Quartz는 `markdownLinkResolution: "shortest"`에서 **경로 없는 bare link만** 파일명 매칭으로 구제하고 경로형 링크는 그 경로 그대로 absolute 해석하므로, 경로가 틀리면 **배포 사이트에서 404**다 — 로컬 감사는 초록불인데 사이트만 깨지는 사각지대. 실제로 이 틈으로 55건이 쌓여 있었다(교정 완료). 대상이 유일하게 결정되면 `WRONG PATH (auto-fixable)`, 같은 stem이 여러 파일에 있으면 `(ambiguous)`로 분리. 폴더 자체를 가리키는 링크(28건)는 Quartz `FolderPage`가 받으므로 info 버킷 — 깨짐 아님. `CROSS_TIER_PREFIXES`(sources·agenda·note-meeting·slides 등)는 검사 제외 — 배포 대상이 아니라 경로 규약이 다르다. **`wiki`는 여기 넣지 않는다**: 배포 시 `wiki/` *내용물*이 content 루트가 되므로 `[[wiki/...]]` 접두어는 사이트 기준으로 틀린 경로다. `INDEX_EXEMPT_DIRS`(현재 `wiki/_meta/`)는 **등재 의무만** 면제 — 라우팅용 참조 문서라 독자용 카탈로그에 넣을 대상이 아니다. `SKIP_DIRS`가 아니라 별도 상수인 이유: `SKIP_DIRS`에 넣으면 link 대상 해석에서도 빠져 `[[_meta/categories]]`가 broken으로 잡히고, `pages` 자체에서 빼면 그 페이지의 **나가는** 링크가 깨짐 검사에서 누락된다 (2026-07-31) |
| `overview-catalogue-lint.py` | signal | 위 항목의 **좁은 짝**: 각 overview가 index.md에 자기 `- [[overviews/x]]` **카탈로그 목록 항목**을 갖는가 = 목록을 훑는 독자에게 보이는가. link-integrity는 index.md 안 어디든 wikilink 한 번이면 커버리지로 세므로, **다른 항목 설명문에만 언급된 페이지는 통과시킨다** — 그 사각지대만 본다. 2026-07-18 실측 근거: `patient-consultation-communication-protocol`이 2026-06-03 생성 후 약 6주간 blockquote 언급만 있고 카탈로그 항목이 없었는데 link-integrity 로그 42개 어디에도 안 나타났다(설계상 정상). 동시점 관례는 242개 중 239개가 bullet 항목·blockquote-only는 그 1건뿐이라 규칙이 분명하다. dangling(항목→실존X)도 함께 검사 |
| `overview-source-path-lint.py` | signal | overview frontmatter **근거 목록**(`source_papers`·`source_wiki` 등)의 경로가 실제 페이지로 이어지는가. `link-integrity`는 **본문** 위키링크만, `relations-audit`은 `relations:` target만 봐서 이 목록은 어느 감사도 안 봤다 — 2026-12-08 실측: 논문을 하위 폴더로 옮긴 뒤 갱신되지 않은 경로 **191개(overview 33편)**, 전부 초록불. MOVED(같은 stem 1개 → 새 경로 제안)·AMBIGUOUS(여러 개)·MISSING(없음)으로 분류. `category`·`tags`·`aliases`는 폴더명이라 제외. `wiki/` 접두사·`.md` 접미사 두 형식이 섞여 있어 정규화 후 비교. |
| `interactive-staleness.py` | signal | 임상 interactive 도구의 `source_wiki` 근거가 도구보다 git상 최신이면 STALE(LLM 재작성 후보), 근거 경로 소실이면 BROKEN. meta/통계 도구는 제외(build-wiki-stats.py가 배포 때 재생성). 임상 수치 자동 재작성은 Rule #1 위배라 신호만 |
| `find-contradiction-candidates.py` | signal | 본문에 명시적 충돌 표현(contradict/counterpoint/반박 등)이 있으나 **그 쌍이 아직 판단되지 않은** 논쟁 레이더 백필 후보. "판단됨"의 정의는 아래 *논쟁 레이더 — 억제 조건* 참조 (억제가 이 감사의 설계 전부다). Tier1(키워드에 가장 가까운 wikilink로 대상 지목)·Tier2(대상 불명/너무 멂/동일 줄 비최근접/soft). 기계가 충돌을 확정하지 않고 신호만 — LLM이 두 페이지 읽고 판단해 엣지를 단다. **type_hint를 그대로 엣지로 옮기지 말 것** — 2026-07-17 전수 검토에서 contradicts 계열 지목 122건 중 실제 contradicts는 1건이었다 |
| `content-lint.py` | signal | frontmatter lint가 못 보는 **본문 내용 규칙**을 결정론으로 검사: (A) 이중언어 세줄요약 쌍 + overview 한국어 핵심요약 콜아웃, (B) heading 태그 일관성, (C) wiki↔source cross-tier 정합(`source:` 실존·pmid 일치), (D) 레거시 frontmatter 키 `confidence:`(2026-07-15에 `evidence_level:`로 개명) — 소비 측이 두 키를 다 읽어서 **다른 어느 감사에도 안 걸리는** 드리프트. 발견 시 `scripts/migrate-confidence-field.py --apply`로 일괄 수정, (E) 본문에 `(incomplete)`만 남은 빈 요약 줄(2026-07-05 세줄요약 일괄 변환의 잔재, 2026-12-24 도입 시 813페이지). 짝 위키 요약을 그대로 복사하지 말 것 — 표본 20편 중 3편은 결론이 틀렸고 8편은 원문보다 강했다. 원문 대조 후 두 계층을 함께 고친다 |
| `retraction-audit.py` | signal | `retraction_status: RETRACTED` 페이지가 **인용 사고를 실제로 막는 구조**인지 검사. 핵심은 **경고가 섹션 제목 안에 있는가** — QMD는 청크로 검색하므로 페이지 상단 콜아웃은 `## Results` 청크에 따라오지 않는다(사람이 페이지를 열 때만 작동하는 경고는 답변 생성 경로를 못 막는다). 그 외: 필수 3섹션(Why This Page Exists / What We Can NOT Use / What It Does Tell Us), typed 엣지 **양방향 0**(철회 논문이 overview 합성에 살아있는 관계로 조립되면 안 됨). 역방향으로 필드 누락 의심도 검출. `grep retracted`는 교정과 'canine retraction'(견인)에 걸려 못 쓰므로 기계 판독 고리는 `retraction_status:` 필드뿐 |
| `overview-volatility-audit.py` | signal | **채점 단위가 페이지가 아니라 overview**인 유일한 감사 — 논문이 뭐라고 했는지는 안 바뀌고, 바뀌는 건 그 논문들을 묶어 내린 결론이다. 새 신호를 수집하지 않고 기존 감사 신호를 종합 단위로 롤업해 "어느 결론이 먼저 뒤집힐까"로 정렬한다. 성분: ①마지막 thesis 편집 이후 유입 논문 수(신규 신호) ②thesis 노후 ③구성 논문 간 `contradicts`×2+`refines` ④고근거(sr+ma/sr/rct) 중 7년 경과+`superseded_by` 없는 비율 ⑤최신 논문 공백. 철회 논문 포함은 점수 성분이 아니라 **하드 플래그**(점수에 녹이면 묻힌다). 두 함정이 실측으로 확인돼 대응돼 있다 — (a) 구성 논문을 `source_papers` frontmatter로만 읽으면 안 된다(2026-08-02 실측 262편 중 90편만 보유, 나머지는 본문 wikilink뿐이라 ③④⑤가 통째로 죽었다), (b) 정비 커밋(overview 10편 이상 동시 수정)을 thesis 편집으로 세면 안 된다(229편 필드 마이그레이션 하나에 전편 나이가 15~19일로 붕괴했고 ①churn도 같이 오염됐다). ②의 정규화 상한은 리포 히스토리 창에 자동 연동 — 첫 커밋이 2026-05-18이라 고정 365일 상한에서는 성분이 죽는다. 가중치·티어 경계는 캘리브레이션 전 잠정값이므로 **절대점수가 아니라 티어와 성분 내역으로 읽을 것**. (c) ③ 논쟁은 **판정 끝난 충돌을 세지 않는다**(2026-11-21) — 적색 4편 전부 ③이 1.00 포화였고, immediate-implant 허브의 contradicts 8건 중 4건이 full 대체된 Mello 2017에 걸려 있어 본문이 "해소됨"이라 적어도 점수는 내려갈 수 없었다. 제외 조건은 한쪽이 `full` 대체됐거나 그 쌍 자체가 대체 판정(A `superseded_by` B)을 받은 경우뿐이고, *제3의* 논문에 `partial` 대체된 쪽의 충돌은 계속 센다(partial은 축별이라 합성되지 않는다). 같은 쌍의 양방향 엣지(A→B·B→A)는 1건으로 센다. 제외분은 로그에 `(+판정 N)`으로 남긴다 — 뮤트가 아니라 이동. 적용 결과 적색 4→0·주황 22→17, 제외 14쌍 표본 전수 대조로 규칙 일치 확인. (d) ① churn은 **distinct 논문 stem 순증**이다(2026-12-19) — 수기 점검에서 overview 상호링크(`[[overviews/x]]`)가 논문으로 셌고(invisalign-itero 3·mandibular-anesthesia 1, 실제 0), 한 커밋이 같은 논문을 `source_papers:`와 본문 bullet에 같이 넣으면 2로 셌다(miniscrew-stability 2, 실제 1). `overviews/` 대상 제외 + stem 중복 제거로 고쳤고, 커밋별 순증은 차집합이 아니라 개수 차라 저자명·연도 stem rename은 여전히 0이다. 적용 결과 전체 churn 합 32→4, 주황 18→17(osteotomy-drilling-heat 관찰 강등), 적색 1 불변. **한계: churn은 overview 파일에 링크된 논문만 본다** — thesis 이후 인제스트됐지만 아무도 overview에 연결하지 않은 주제 논문은 0으로 보인다(예: 2026-09-14 이후 IANB 실패·보조마취 논문 10편이 mandibular-anesthesia overview에 하나도 링크 안 됨). churn 0은 "새 근거 없음"이 아니라 "연결된 새 근거 없음"이다. 주제 매칭은 의도적으로 넣지 않았다. `interactives/volatility-index.html`은 `--html` 로만 생성 |
| `deploy-health.py` | signal | **유일하게 리포 바깥(GitHub Actions)을 보는 감사.** 최신 Pages 배포의 conclusion과 **연속 실패 횟수·경과 시간**을 로컬 감사 출력에 끌어온다. 2026-08-25 사고가 존재 이유다 — overview 하나의 `date:` 키 중복으로 배포가 **29시간 넘게** 죽어 있었는데 로컬 감사 21개도 CI Wiki Lint도 전부 초록불이었고, 발견 경로는 사람이 우연히 사이트를 열어본 것뿐이었다. `.github/workflows/deploy-pages.yml`의 `notify-failure` 잡과 **두 겹**을 이룬다: 그쪽은 실패 시 리포에 이슈를 남겨 **사라지지 않게** 하고(단, 누가 GitHub을 봐야 보인다), 이쪽은 매일 도는 감사 출력에 실어 **찾아오지 않아도 보이게** 한다. `gh` CLI가 없거나 미인증·오프라인이면 조용히 SKIP하고 exit 0 — 감사는 거울이지 gate가 아니다. `from __future__ import annotations`로 구 python3(3.9)에서도 돈다 (PEP604 함정 회피) |
| `retrieval-health.py` | signal | **다른 22개 감사가 전부 못 보는 축 — 검색층.** 나머지는 전부 *"파일이 옳은가"*를 보지만 **답변 경로는 파일이 아니라 인덱스를 지난다.** 페이지를 고쳐도 색인이 옛것을 들고 있으면 검색은 고치기 전 내용을 계속 내놓는다 — 페이지는 맞는데 답이 틀리는, 어느 감사에도 안 걸리는 실패다. 2026-07-17에 철회 논문 페이지를 고쳐놓고 재색인을 빠뜨려 **10시간 동안 철회 경고 없는 옛 청크가 검색**됐고, 인덱스 대상을 고친 55일 중 23일(42%)이 이 창에 노출됐다. `deploy-health`가 배포에 대해 한 일(리포 바깥 상태를 매일 도는 출력에 끌어와 *찾아가지 않아도 보이게*)을 검색에 대해 한다. 6가지를 본다 — ①컬렉션 설정·경로 실존(컬렉션이 설정에서 조용히 빠지면 그 티어가 통째로 검색에서 사라진다) ②인덱스보다 새 `.md` 수 ③디스크 vs 인덱스 **문서 수**(mtime이 신선해도 문서가 누락/잔존일 수 있다) ④임베딩 `Pending` ⑤고아 벡터 ⑥주간 `qmd-cleanup` 잡의 마지막 완주. **신선도는 `index.sqlite` 하나만 보면 안 된다** — QMD는 WAL 모드로 써서 쓰기가 `-wal`에 들어가고 본 파일 mtime은 체크포인트 때만 움직인다. 실측 2026-09-03: 재색인 **직후**에도 본 파일 00:07 / `-wal` 09:25라 본 파일만 보는 초안이 "재색인 필요"를 띄웠다 — 정상인 날마다 우는 경고는 곧 무시되므로 없느니만 못하다. `Pending:`·`Orphaned:` 줄은 **값이 0이면 qmd가 줄 자체를 안 찍으므로**, 앵커(`QMD Status`)로 *출력 형식이 맞는지* 먼저 확인한 뒤에만 부재를 0으로 읽는다 (앵커 없이 0으로 읽으면 형식이 바뀐 날 조용히 초록불, unknown으로 읽으면 정상인 날마다 거짓 경고). 고아 벡터는 그 자체보다 **치우는 잡이 살아있는가**가 신호라, 클린업이 정상이면 INFO로만 낸다. qmd 미설치·데몬 사망·설정 부재면 조용히 SKIP + exit 0 |
| `self-claim-lint.py` | signal | overview가 **자기 자신에 대해** 적은 수치("Synthesis of N papers")를 `source_papers`·본문 위키링크와 대조. 287편 중 **177편이 자기 수치를 적고 있고**, 인제스트는 위키링크만 밀어넣고 **문장의 숫자는 아무도 고치지 않는다** — 실측 2026-09-03 WARN 23편, 방향은 대부분 주장<실제(`keratinized-mucosa` 주장 10/실제 24 — 원래 10편 페이지에 wound-healing 축이 붙어 24편이 됐는데 첫 문장만 10에 멈춤). `lint`(frontmatter)·`content-lint`(섹션 존재)·`overview-coverage-lint`(인용률) 어디에도 안 걸리는데, **독자가 가장 먼저 신뢰하는 문장**이다. **억제가 설계의 전부** — 본문의 "N papers/studies" 2,735건은 대부분 문헌 서술이라 세 겹으로 좁힌다: ①**위치** — `## Three-line Summary` 안에서만(정의상 페이지 자신에 대한 서술). ②**괄호 제거** — 자기서술은 자기 구성을 괄호로 밝히므로(`Synthesis of six papers (1 systematic synthesis of 92 studies, …)`) 괄호를 안 지우면 **안쪽 92를 페이지의 주장으로 읽는다**(실제로 최대 이상치가 이 오탐이었다). ③**어휘가 아니라 문형** — 초안의 "숫자 근처 SR/RCT면 문헌" 가드는 **거꾸로였다**: 자기서술이 자기 구성을 SR·RCT로 밝히는 게 더 흔하다. 기준은 2개(`source_papers`·링크논문)이고 **둘 다와 어긋날 때만 WARN** — 구성 논문을 `source_papers`로만 읽으면 안 된다는 volatility-audit의 2026-08-02 실측(262편 중 90편만 보유) 때문이다. 두 기준끼리 어긋나는 것은 `source_papers` 노후 신호라 INFO로 따로 낸다. **한국어 `N편 종합`은 주장 추출에 쓰지 않는다** — 문형이 자유로워 "SR/MA 3편 종합"(구성이 SR 3편)·"논문 8편 + …"(합산)·문헌 인용이 섞이고, 폴백을 넣으면 WARN이 23→39로 늘지만 늘어난 16건이 전부 검증 불가라 상위 목록이 오탐으로 찬다. KO는 **EN↔KO 대조**(같은 페이지가 두 언어로 다른 수를 말하는 경우, 실측 1편)에만 쓴다. `--fix` 없음 — 기계가 숫자만 고치면 괄호의 구성 내역과 어긋난다 |
| `golden-question-check.py` | signal | **다른 25개 감사가 못 보는 축 — 답변이 찾아지는가.** 나머지는 전부 페이지가 *옳은가*를 묻고, `retrieval-health`조차 인덱스가 *신선한가*까지만 본다. "임상 질문 → 엉뚱한 페이지"는 전 감사 초록불로 통과한다. 고정 문항 30개를 검색에 태워 **기대 페이지가 상위 K에 잡히는지만** 본다 — 답의 내용은 판정하지 않고 LLM·웹을 안 쓰므로 Rule #1과 무관하다. **lex 기본·vec은 수동**: 실측 `qmd search` 0.24초 vs `qmd vsearch` **19.6초**(호출마다 임베딩 모델 콜드스타트) — 30문항이면 5초 vs 10분이라 일일 감사에 벡터를 넣으면 감사 전체가 벡터 대기가 된다. 문항마다 `lex`(키워드형)·`q`(자연어형)를 함께 갖는 이유는 **두 축의 질의 형태가 다르기 때문**이다: 실측상 한국어 *전체 문장*을 BM25에 넣으면 `No results found`이고(조사·의문형이 토큰을 죽인다) 같은 뜻의 키워드는 잘 잡힌다 — 영어 본문 + 한국어 세줄요약이라는 이 리포의 구조 탓이다. **qmd BM25는 AND 의미론**이라 단어를 더할수록 결과가 줄고 5단어면 0건이 되기 쉽다(`TMD 관리 근거` 5건 → `TMD 관리 근거 교합안정장치 운동요법` 0건) — lex는 2~4개 변별어로 쓴다. 도입 시점 실측 **24/30(80%)**, 실패 6건은 **전부 같은 패턴 — 구성 논문이 overview보다 상위**다. 종합 페이지를 지식의 핵심으로 삼는 위키에서 키워드 검색이 원료 논문을 먼저 내놓는다는 뜻으로, 이 감사가 드러내려던 신호 그 자체다. 그 6건은 fixture의 `known_miss`에 사유와 함께 등재해 **REGRESSION과 분리 집계**한다 — 늘 빨간 감사는 곧 안 읽히고(decay 308건이 그렇게 죽었다), 다만 억제는 **뮤트가 아니라 이동**이라 계속 세어 출력한다. **문항을 통과시키려고 고치지 말 것** — 통과하도록 다듬은 문항은 아무것도 측정하지 않는다. 도구 오용(5단어 AND)의 교정만 허용된다 |
| `deviation-audit.py` | signal | `logs/ingest-deviations.md` 집계 — SOP 개정 후보 출력 (Rule-of-Three trigger).
| `parse-gap-flag-audit.py` | signal | **Gemini 프레임워크 항목 2 커버.** `sources/*.md` 에서 `[원문 표 대조 필요]` 플래그를 추적한다. 플래그가 `--days`(기본 30일) 이상 미해결이면 WARN — 수동 PDF 대조 없이 LLM 추론 수치가 오랫동안 남아 있는 상태다. `source_collection: pubmed-abstract` 고근거 소스(sr+ma/sr/rct/prospective/retrospective)는 별도 INFO 버킷: 전문이 없어 PDF 검증 자체가 구조적으로 불가능하므로 WARN 으로 올리지 않고 개수만 추적한다. `logs/parse-gap-flag-audit.md` 에 기록. |
| `source-provenance-lint.py` | signal | **Gemini 프레임워크 항목 3+5 커버.** `sources/*.md` 에서 (A) `## Limitations` 섹션 존재 여부와 (B) `(Results §...)` / `[Table X]` 형태 출처 주석 존재 여부를 검사. 2026-05-27 이후 인제스트만 (`--since` 조정 가능 — 소급하면 300건+ 경고). A: 고근거(sr+ma/sr/rct/prospective/retrospective)에서 없으면 WARN, 나머지는 INFO. B: 임상 테이블 없는 유형(case-report/in-vitro/animal/narrative-review 등)은 INFO, 나머지는 WARN. `logs/source-provenance-lint.md` 에 기록. | **억제가 이 감사의 설계 절반이다** — 원판은 누적 ≥3 기준이었고, 로그가 334건까지 자라자 **20종 중 16종이 후보**로 찍혀 신호가 죽었다 (2026-08-25 실측). 논쟁 레이더와 같은 교훈: *억제되지 않는 신호는 끌 수 없고, 끌 수 없는 신호는 노이즈가 된다.* 억제 3겹 — **①판단 기록형 6종 제외**(`relation`/`category`/`confidence`/`supersession`/`evidence-level`/`reporting-judgment`): SOP 위반이 아니라 **SOP가 시킨 대로 판단을 남긴 것**이라 개정 후보로 띄우는 게 범주 오류다(실측 100건, 전체의 30%). **②자기소멸형 제외**(`batch-relation-pending`): "배치라 relations를 나중에 달겠다"는 예고이고 2026-08-25 전수 확인에서 17건 **전부** relations 8~26개로 해소돼 있었는데 로그가 append-only라 영구히 카운트됐다. **③임계값을 누적수가 아닌 최근 30일 창으로**(`--window`로 조정): 누적수는 위키가 사는 한 단조증가라 임계값이 의미를 잃는다 — 판단 기준은 "지금 반복되고 있는가"다. 억제는 **뮤트가 아니라 이동**이다 — 제외된 유형도 하단 참고 블록에 누적/최근 수와 함께 계속 출력한다(supersession-audit의 `chain intentional`과 같은 처리). `EXTERNAL_CONSTRAINT_TYPES`(abstract-only·empty/partial-pmc-text·no-doi·date-fallback)는 후보에서 빼지 않되 근본원인이 페이월·PMC 추출이라 SOP 개정 폭이 좁다고 태그만 단다. 적용 후 후보 16종 → 5종(그중 실제 공정결함 3종) |

**Signals never block.** They're a mirror — the principle is that ingest pressure self-corrects via visibility, not via gates (which trigger burnout/avoidance in clinical workflows). This is a load-bearing design choice, not laziness; see *Design Principles* in `CLAUDE.md`.

## 논쟁 레이더 — 억제 조건

키워드 매칭은 오탐이 지배적이라(2026-07-17 전수 검토: contradicts 계열 122건 중 실제 1건) **무엇을 억제하느냐가 이 감사의 설계 전부**다. 억제되지 않는 신호는 끌 수 없고, 끌 수 없는 신호는 노이즈가 된다.

**① 이미 판단된 쌍 — typed 엣지·supersession (양방향)**

`relations:` 엣지는 **타입 무관**으로 억제한다. contradicts/refines만 인정하던 시절엔 extends·reinforces로 이미 연결된 쌍이 매일 재방출됐다(2026-07-17: Tier1 122건 중 96건이 이 오탐, 전수 검토 결과 96건 모두 기존 타입이 옳았다).

판단의 근거는 **네 방향 모두**에서 읽는다 — 어느 쪽에 기록됐든 저자가 그 쌍을 보고 판단했다는 사실은 같기 때문이다.

- 자기 `relations:` 엣지
- 자기 `superseded_by:` 포인터 *(2026-08-15 추가)* — 대체 관계는 `relations:`가 아니라 전용 필드에 산다. 레이더가 그걸 몰라서, **정상 처리를 마친** 대체 쌍이 매일 돌아왔다. 대체 배너 문구가 "뒤집음"·"overturn" 그 자체다.
- **자기가 대체한** 옛 페이지 (역방향 색인) *(2026-08-15 추가)* — `superseded_by:`는 옛 페이지에 있으므로, 새 논문이 자기가 뒤집은 옛 논문을 언급하는 (더 흔한) 방향은 위 항목으로 안 잡힌다. `canullo-2021 → avila-ortiz-2019`가 이 구멍으로 Tier 1에 재등장했다.
- **다른 페이지가 이쪽으로 단** 엣지 (incoming 색인) *(2026-08-15 추가)* — 엣지는 한쪽에만 단다. `farina-2026 extends → lamont-2018`이 있는데도 `lamont-2018 → farina-2026`이, `gehrke-2020`·`di-fiore-2018`이 osteotomy overview로 엣지를 갖고 있는데도 그 반대 방향이 후보로 떴다.

대체 배너는 여러 줄 Obsidian 콜아웃이고 링크는 헤더 줄에만 있는데 **충돌 키워드는 항상 둘째 줄에 있어**, 후속 `>` 줄이 헤더 target을 상속하게 했다. 상속은 **대체 배너로만** 한정한다 — 모든 blockquote로 넓히면 `[!summary] 한국어 핵심요약`에서 앞 bullet 링크가 뒤 bullet으로 새어 과억제된다. `--selftest`가 배너 4가지 표기와 **매치되면 안 되는** 콜아웃 2가지를 함께 고정한다.

**② 부정문 — 충돌의 *부인*** *(2026-07-18)*

"reinforcing rather than **overturning**", "이는 결론을 **뒤집는** 것이 아니라"처럼 키워드가 부정 안에 있으면 충돌이 아니다. 부정어는 키워드에 **통사적으로 붙어** 있어야 한다 — 초안은 앞 60자에서 맨 `no`를 찾다가 진짜 신호를 죽였다("found **no** pain difference …, **whereas** this RCT detects a penalty"에서 `no`는 연구 결과의 일부지 whereas의 부정이 아니다). 그래서 맨 `no`는 빼고, 창을 30자로 좁히고, 뒤쪽 창은 한국어 전용으로 뒀다(한국어는 부정이 키워드 뒤에 온다). 회귀 테스트 12케이스가 `--selftest`에 있다 — **필터를 손대면 먼저 돌릴 것.**

**③ 검토했고 엣지 불필요 — `logs/relation-negatives.md`**

판정 결과가 "엣지 없음"이면 엣지가 안 생기므로 다음날 같은 후보가 그대로 뜬다. 판정 노동이 통째로 증발하는 구조다. 이 대장이 그 빠진 반쪽이다 — **부정 판정도 지식이다.**

키는 `(source, target, 충돌문장 해시)`다. `(source, target)`만으로 잡으면 페이지가 개정돼 **진짜 충돌이 새로 생겨도** 영원히 억제된다. 문장이 바뀌면 해시가 달라져 자동으로 재검토 대상이 되는 것이 옳은 동작이다. 대상 미지정 후보는 target을 `NOTARGET`으로 적는다. 기록은 `scripts/log-relation-negative.py <source> <target|NOTARGET> "<문장>" "<사유>"`.

**억제가 도달할 수 없는 지점** — 2026-08-15에 Tier1/Tier2를 0/0으로 비우며 76건을 전수 판정한 결과, 최대 그룹(HIGH-no-target 46건)은 구조적으로 대장 행 말고는 답이 없었다: 이미 다른 곳에 typed된 충돌을 산문으로 서술하거나(줄에 링크가 없다), 논문 **자기 내부**의 불일치·결과 요약이거나, 같은 문장이 스스로 해소하는 겉보기 충돌이거나(투여경로·인구집단 차이), 페이지에 이미 "공식 엣지는 달지 않는다"고 적힌 판정이었다. 나머지 오탐의 최대 원인은 **최근접 링크 규칙의 대상 오지목** — 문장이 말하는 충돌 상대가 같은 줄의 다른 논문인데 키워드에 가까운 링크가 엉뚱하게 집히는 경우다.

## The three compounding metrics

Run daily (manual or cron). Watch these over time:

- **synthesis-backlog %**: should trend up (more sources getting linked from overviews).
- **category-overflow count**: should trend down as overviews get written.
- **thesis-staleness warn/info**: should stay low — overview 본문이 정기적으로 refresh되는지 보는 signal.

## Closing the loop — audit signals → morning briefing

Audits only compound if someone reads them; leaving that to memory is the weak link. The intended terminal is a one-line badge in the morning-briefing pipeline (STALE overview N건, category-overflow N건, BROKEN link N건) so the day's top signals surface without opening `logs/`. Design: `agenda/2026-07-15_audit-to-briefing-bridge.md`.

Design rationale (audit set): see `agenda/2026-05-26_synthesis-enforcement-setup.md`.

---

## 커버리지 갭 — Gemini 프레임워크 대조 (2026-11-15)

Gemini의 9항목 프레임워크와 현재 26개 감사를 대조한 갭 분석. 근거: `agenda/2026-11-15_audit-coverage-gap-gemini-framework.md`.

### 커버됨 (5/9)

| 항목 | 담당 감사 |
|---|---|
| 4. 연구 설계 메타데이터 분리 | `lint.py` — evidence_level vocab 전수 검증 |
| 6a. 고아 노트 5% 미만 | `orphan-check.py` + `synthesis-backlog.py` |
| 6b. 깨진 링크 0건 | `link-integrity.py` |
| 7a. 중복 인제스트 차단 | `doi-duplicate-check.py` |
| 9. 코퍼스 외 지식 혼입 차단 | `golden-question-check.py` + `[확인]/[미검증]` 출력 태그 |

### 갭 — 현재 감사에 없음 (4/9)

**자동화 불가 — 수동 하이브리드만 가능:**

- **항목 1. 수치 원문 일치율 100%**: 주요 수치($n$, $p$-value, CI)를 원문 PDF와 대조. LLM이 수치를 오독하거나 군(Group)을 뒤섞는 오류는 deterministic 감사로 잡을 수 없다. 권장 절차: 주간 신규 인제스트 10%를 무작위 추출해 `papers/{stem}.pdf` Results 섹션과 수동 대조. 위반 발견 시 `logs/ingest-deviations.md`에 `data-integrity` 유형으로 기록 → `deviation-audit.py`가 Rule-of-Three trigger.

**신규 감사 스크립트로 커버 가능:**

- **항목 2. 파싱 결측 플래그**: `sources/*.md`에 `[원문 표 대조 필요]` 태그가 적절히 쓰이고 있는지 — 최근 30일 인제스트 중 태그 없는 파일 비율. 다단 레이아웃 논문(`pmc-empty-fulltext`계열)에서 태그 의무화 여부 확인. → 제안 스크립트: `parse-gap-flag-audit.py`
- **항목 3 + 5. 출처 위치 Provenance + 한계점 보존**: `sources/*.md`에 `## Limitations` 섹션이 존재하는가 (항목 5). 주요 결론에 `(Results Table X)` 형태의 출처 주석이 붙어 있는가 (항목 3). → 제안 스크립트: `source-provenance-lint.py`

**부분 커버 — 제시 방식 미검증:**

- **항목 7b. 용어 파편화**: `doi-duplicate-check.py`는 같은 논문의 중복 stem을 잡지만, `BIC` vs `Bone-to-Implant Contact` vs `BIC率`처럼 태그·카테고리가 약어/풀네임/한국어로 파편화되는 경우는 미검사. 작은 코퍼스에서는 수동 태그 감사가 현실적.
- **항목 8. 상충 근거 병렬 제시 방식**: `find-contradiction-candidates.py`는 갭(엣지 없는 충돌 쌍)을 탐지하지만, 이미 `relations:` 엣지가 달린 쌍의 **답변 내 병렬 제시 방식**은 감사 범위 밖. `golden-question-check.py`의 문항 중 "상충 근거가 있는 주제" 타입을 추가해 답변 품질을 간접 모니터링하는 방향이 현실적.
