#!/usr/bin/env python3
"""
interactives/index.html 자동 생성기.

각 interactives/*.html 상단 주석 frontmatter(title/date/status/category)를
단일 진실원천으로 삼아 카탈로그 페이지를 생성한다. 수기 카드 추가를 없애
도구 누락(invisible) 재발을 막는다.

실행: python3 scripts/build-interactives-index.py   (repo 루트 기준)
출력: interactives/index.html  (덮어쓰기)

category 미지정/미정의 파일은 '기타 · 미분류' 버킷으로 떨어져 절대 누락되지 않는다.
"""

import re
import sys
import html
from datetime import date
from pathlib import Path

# 스크립트 위치 기준으로 repo 경로 해석 (cwd 무관)
ROOT = Path(__file__).resolve().parent.parent
INTERACTIVES = ROOT / "interactives"
OUT = INTERACTIVES / "index.html"

# 배포 시점 날짜 — 카드 href에 ?v=YYYYMMDD 를 붙여 브라우저 캐시 무효화
BUILD_DATE = date.today().strftime("%Y%m%d")

# 카테고리 표시 순서 + 한글 라벨. 키는 frontmatter의 category: 값과 일치.
# 임상 흐름 순: 임플란트 → 골·연조직 → 근관·수복·보철 → 교합 → 치주·예방 → 구강내과 →
# 약물 → 교정 → 영상 → 환자운영 → 레퍼런스 → 메타.
# ※ 이 목록이 인덱스 표시 카테고리의 단일 출처다 (wiki/_meta/categories.md의 논문 라우팅
#   카테고리와는 다른 축 — 그쪽 값을 쓴 도구는 아래 ALIASES가 흡수한다).
CATEGORIES = [
    ("implant-stability",      "임플란트 — 안정성·로딩 (ISQ·RFA)"),
    ("implant-placement",      "임플란트 — 식립·드릴링·골질"),
    ("implant-immediate",      "임플란트 — 즉시식립·소켓쉴드"),
    ("systemic-disease",       "전신질환·임플란트 위험 (당뇨·골다공증·내과)"),
    ("bone-graft",             "골증대·발치와 보존(ARP)·상악동·발치"),
    ("soft-tissue",            "연조직·각화점막·치주성형"),
    ("endo",                   "근관치료 — 탐색·세정·파절"),
    ("resto",                  "수복·접착"),
    ("prosth",                 "보철 — 재료·적합도·의치"),
    ("anatomy",                "해부·생리 — 저작근·악관절·구강구조"),
    ("occlusion",              "교합·TMD·이갈이"),
    ("perio",                  "치주 — 진단·치료"),
    ("prevention-maintenance", "예방·유지관리 — 세균막·과민증·구취"),
    ("caries-prevention",      "우식·침식·구강미생물"),
    ("oral-medicine",          "구강내과 — 점막질환"),
    ("drug",                   "약물·처방·통증관리"),
    ("dental-emergency",       "치과응급 — 트리아지·응급처치·실신·약물"),
    ("ortho",                  "교정"),
    ("imaging",                "영상·방사선·AI"),
    ("patient-ops",            "환자 커뮤니케이션·행동·운영"),
    ("role-portal",            "역할별 포털 — 원장·위생사·데스크"),
    ("reference",              "레퍼런스·유틸리티"),
    ("meta",                   "메타 · 위키 성장"),
    ("weekly-card",            "이번 주 핵심 근거 카드 — 주간 팀 브리핑"),
]

# wiki 카테고리 taxonomy(wiki/_meta/categories.md)나 옛 키를 쓴 도구를 표시 버킷으로 흡수.
# 2026-08-27: 30개 도구가 wiki 카테고리 값(bone-regeneration, endodontics, tmj …)을 달고
# '기타·미분류'로 몰려 있었던 사고의 재발 방지 장치. frontmatter를 정규 키로 고치는 것이
# 우선이고, 이 맵은 안전망이다.
ALIASES = {
    "implants": "implant-placement",
    "implants/isq": "implant-stability",
    "implants/survival": "systemic-disease",   # HbA1c·생존율 — 전신질환 버킷
    "implant-prosthesis": "prosth",
    "immediate-implant": "implant-immediate",
    "bone-regeneration": "bone-graft",
    "sinus-lift": "bone-graft",
    "bone-sinus-soft": "bone-graft",           # 옛 통합 버킷
    "oral-surgery": "bone-graft",              # 발치·창상치유 → 발치와 보존 버킷
    "periodontics": "perio",
    "perio-maintenance": "prevention-maintenance",
    "endodontics": "endo",
    "endo-resto": "resto",                     # 옛 통합 버킷
    "post-and-core": "resto",
    "resin-bonding": "resto",
    "dental-materials": "prosth",
    "prosthetic-materials": "prosth",
    "complete-denture": "prosth",
    "tmj": "occlusion",
    "oral-mucosal-disease": "oral-medicine",
    "drug/analgesics": "drug",
    "drug/antibiotics": "drug",
    "orthodontics": "ortho",                   # wiki taxonomy 키 흡수
    "artificial-intelligence": "imaging",
    "radiology": "imaging",
    "practice-management": "role-portal",      # 역할 포털 버킷
    "overviews": "meta",
    # 서브카테고리 흡수 (frontmatter를 고치는 것이 우선; 이 맵은 안전망)
    "bone-biology": "implant-placement",          # 임플란트 주위 골형성 → 골질 버킷
    "drug/systemic-disease": "systemic-disease",  # 전신질환·혈액·당뇨 계열
    "orthodontics/clear-aligner": "ortho",        # 교정 서브
    "drug/anticoagulants": "drug",                # 항응고·지혈제 → 약물 버킷
}

FALLBACK_KEY = "_misc"
FALLBACK_LABEL = "기타 · 미분류"

# status -> badge CSS class (index.html <style>에 정의됨). 미지정은 draft로.
KNOWN_STATUS = {"done", "review", "in-progress", "draft"}


def parse_frontmatter(text: str) -> dict:
    """상단 <!-- --- ... --- --> 주석 블록에서 key: value 추출."""
    m = re.search(r"<!--\s*\n---\s*\n(.*?)\n---\s*\n-->", text, flags=re.S)
    block = m.group(1) if m else text[:800]
    fm = {}
    for line in block.split("\n"):
        km = re.match(r"^([a-zA-Z_]+):\s*(.*)$", line)
        if km:
            key, val = km.group(1), km.group(2).strip()
            val = val.strip('"').strip("'")
            if key not in fm:  # 첫 등장만 (중첩 source_wiki 등 무시)
                fm[key] = val
    return fm


def collect():
    tools = []
    for p in sorted(INTERACTIVES.glob("*.html")):
        if p.name == "index.html":
            continue
        fm = parse_frontmatter(p.read_text(encoding="utf-8"))
        cat = fm.get("category", "").strip() or FALLBACK_KEY
        valid_keys = {k for k, _ in CATEGORIES}
        # 파일명 패턴 강제 오버라이드 — frontmatter 오기입 방어 (2026-11-19)
        if p.name.endswith("_team-weekly-card.html"):
            cat = "weekly-card"
        elif cat not in valid_keys:
            cat = ALIASES.get(cat, FALLBACK_KEY)  # wiki taxonomy 값 흡수
        if cat not in valid_keys:
            cat = FALLBACK_KEY
        status = fm.get("status", "draft").strip()
        if status not in KNOWN_STATUS:
            status = "draft"
        tools.append({
            "file": p.name,
            "title": fm.get("title", p.stem),
            "date": fm.get("date", ""),
            "status": status,
            "category": cat,
        })
    return tools


def render_card(t: dict) -> str:
    title = html.escape(t["title"])
    # date: AUTO = 배포 때마다 재생성되는 라이브 도구 (wiki-stats-live·radar·volatility).
    # 카드에 'AUTO'라는 날것의 토큰이 노출되던 것을 사람이 읽는 라벨로.
    date_raw = t["date"].strip()
    date_display = "자동 갱신" if date_raw.upper() == "AUTO" else date_raw
    # data-date는 JS "7일 신규 반전" 로직이 사용 (ISO 형식 YYYY-MM-DD; AUTO는 제외)
    data_date_attr = f' data-date="{html.escape(date_raw)}"' if date_raw.upper() != "AUTO" else ""
    # AUTO 도구(매 배포마다 재생성)는 버전 파라미터 불필요; 나머지는 ?v=BUILD_DATE로 캐시 무효화
    ver_param = "" if date_raw.upper() == "AUTO" else f"?v={BUILD_DATE}"
    return (
        f'      <a class="card" href="{t["file"]}{ver_param}"{data_date_attr}>\n'
        f'        <p class="t">{title}</p>\n'
        f'        <div class="meta"><span class="date">{html.escape(date_display)}</span>'
        f'<span class="badge {t["status"]}">{t["status"]}</span></div>\n'
        f'      </a>'
    )


def render_searchbar() -> str:
    return (
        '  <div class="search-wrap">\n'
        '    <input type="text" id="toolSearch" placeholder="도구 이름으로 검색…" autocomplete="off" aria-label="인터랙티브 도구 검색">\n'
        '    <button class="search-clear" id="searchClear" aria-label="검색어 지우기">×</button>\n'
        '  </div>\n'
        '  <div class="search-count" id="searchCount"></div>\n'
        '  <div class="search-no-result" id="searchNoResult">검색 결과가 없습니다.</div>'
    )


def render_quicknav(order: list) -> str:
    links = []
    for key, label in order:
        anchor_key = key.lstrip("_")
        links.append(f'  <a href="#cat-{anchor_key}">{html.escape(label)}</a>')
    return '  <nav class="quicknav" aria-label="카테고리 바로가기">\n' + "\n".join(links) + "\n  </nav>"


def render_section(key: str, label: str, items: list) -> str:
    cards = "\n".join(render_card(t) for t in items)
    return (
        f'  <section id="cat-{key}">\n'
        f'    <h2>{html.escape(label)} <span class="n">{len(items)}</span>'
        f'<a class="top-link" href="#" aria-label="맨 위로">↑ top</a></h2>\n'
        f'    <div class="grid">\n{cards}\n    </div>\n'
        f'  </section>'
    )


_HEAD_TMPL = """<!--
---
title: "LLM Wiki — Interactive Tools 색인"
type: interactive
date: AUTO
status: done
note: "AUTO-GENERATED by scripts/build-interactives-index.py — 손으로 편집하지 말 것. 새 도구는 interactives/에 frontmatter(category 포함) 달고 떨구면 빌드가 카드를 만든다."
---
-->
<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>LLM Wiki — Interactive Tools 색인</title>
<script>
/* llm-wiki index-freshness: PAGE_VERSION 기반 (ETag CDN 불안정 대체) */
(function(){
  var VER='__BUILD_DATE__',VK='_idx_ver',HK='_idx_hidden';
  try{
    var sv=localStorage.getItem(VK);
    if(sv&&sv!==VER){localStorage.setItem(VK,VER);location.reload(true);}
    else localStorage.setItem(VK,VER);
  }catch(e){}
  document.addEventListener('visibilitychange',function(){
    if(document.hidden){try{localStorage.setItem(HK,Date.now());}catch(e){}}
    else{try{
      var ht=parseInt(localStorage.getItem(HK)||'0');
      if(ht&&(Date.now()-ht)>1800000){localStorage.setItem(HK,'0');location.reload(true);}
    }catch(e){}}
  });
})();
</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
<style>
  :root {
    --bg: #faf8f8;
    --card: #ffffff;
    --line: #e5e5e5;
    --gray: #b8b8b8;
    --dark: #2b2b2b;
    --muted: #6b6b6b;
    --secondary: #284b63;
    --tertiary: #84a59d;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0;
    font-family: "Noto Sans KR", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    background: var(--bg);
    color: var(--dark);
    line-height: 1.6;
    -webkit-font-smoothing: antialiased;
  }
  .wrap { max-width: 1000px; margin: 0 auto; padding: 48px 24px 80px; }
  header { border-bottom: 2px solid var(--secondary); padding-bottom: 20px; margin-bottom: 8px; }
  h1 { font-size: 2.09rem; margin: 0 0 6px; color: var(--secondary); letter-spacing: -0.01em; }
  .sub { color: var(--muted); font-size: 1.12rem; margin: 0; }
  .sub code { font-family: "JetBrains Mono", monospace; background: #eef1f3; padding: 1px 6px; border-radius: 4px; font-size: 0.85em; }
  .count { display: inline-block; background: var(--tertiary); color: #fff; font-weight: 700; border-radius: 999px; padding: 2px 12px; font-size: 1rem; margin-left: 8px; vertical-align: middle; }

  section { margin-top: 48px; scroll-margin-top: 16px; }
  section:first-of-type { margin-top: 28px; }
  /* 소제목 = 페이지의 1차 네비게이션. 19개 섹션을 스크롤로 훑으므로
     띠배경 + 굵은 좌측 바 + 개수 칩으로 카드 그리드와 확실히 분리한다. */
  h2 {
    display: flex; align-items: center; gap: 10px; flex-wrap: wrap;
    font-size: 1.43rem; font-weight: 700; letter-spacing: -0.01em; line-height: 1.35;
    color: #1b374a;
    margin: 0 0 20px; padding: 11px 18px;
    background: linear-gradient(90deg, #e8eef2 0%, #eff3f5 55%, rgba(239,243,245,0) 100%);
    border-left: 6px solid var(--secondary);
    border-radius: 0 10px 10px 0;
  }
  h2 .n {
    font-family: "JetBrains Mono", monospace; font-size: 0.92rem; font-weight: 600;
    color: var(--secondary); background: #fff; border: 1px solid #cfdae1;
    border-radius: 999px; padding: 2px 10px; line-height: 1.5;
  }
  h2 .top-link {
    margin-left: auto; font-size: 0.85rem; font-weight: 600;
    color: var(--muted); text-decoration: none;
    opacity: 0.6; transition: opacity .15s ease;
    white-space: nowrap;
  }
  h2 .top-link:hover { opacity: 1; color: var(--secondary); }
  .grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 16px; }
  @media (max-width: 520px) {
    h2 { font-size: 1.32rem; padding: 10px 14px; }
  }

  a.card {
    display: block; background: var(--card); border: 1px solid var(--line); border-radius: 12px;
    padding: 18px 20px; text-decoration: none; color: inherit;
    transition: transform .12s ease, box-shadow .12s ease, border-color .12s ease;
  }
  a.card:hover { transform: translateY(-3px); box-shadow: 0 8px 24px rgba(40,75,99,.12); border-color: var(--tertiary); }
  .card .t { font-weight: 700; font-size: 1.18rem; color: var(--secondary); margin: 0 0 10px; }
  .meta { display: flex; align-items: center; gap: 10px; font-size: 0.94rem; color: var(--muted); }
  .date { font-family: "JetBrains Mono", monospace; }
  .badge { font-size: 0.83rem; font-weight: 600; padding: 2px 9px; border-radius: 999px; text-transform: uppercase; letter-spacing: 0.03em; }
  .badge.done       { background: #e6f4ea; color: #1e7e34; }
  .badge.review     { background: #fff4e0; color: #b8860b; }
  .badge.in-progress{ background: #e7f0fa; color: #2c6cb0; }
  .badge.draft      { background: #f0f0f0; color: #8a8a8a; }

  /* ── 신규 카드 (7일 이내) — 반전 색상 ── */
  /* JS가 data-date를 보고 7일 이내면 .card-new 클래스를 붙임 */
  a.card.card-new {
    background: var(--secondary);
    border-color: var(--secondary);
    color: #fff;
    position: relative;
  }
  a.card.card-new .t { color: #e8f4f8; }
  a.card.card-new .meta { color: rgba(255,255,255,.72); }
  a.card.card-new .date { color: rgba(255,255,255,.72); }
  a.card.card-new .badge.done { background: rgba(255,255,255,.18); color: #aff0b8; }
  a.card.card-new::after {
    content: "NEW";
    position: absolute; top: 10px; right: 12px;
    font-size: 0.66rem; font-weight: 700; letter-spacing: .08em;
    background: var(--tertiary); color: #fff;
    border-radius: 999px; padding: 2px 8px;
  }
  a.card.card-new:hover {
    background: #1b374a;
    border-color: #1b374a;
    box-shadow: 0 8px 24px rgba(40,75,99,.28);
  }

  footer { margin-top: 56px; padding-top: 20px; border-top: 1px solid var(--line); color: var(--gray); font-size: 0.97rem; }
  footer a { color: var(--secondary); }

  /* 검색창 */
  .search-wrap { position: relative; margin: 18px 0 0; }
  .search-wrap input {
    width: 100%; padding: 11px 44px 11px 16px;
    border: 1.5px solid #cfdae1; border-radius: 10px;
    font-family: "Noto Sans KR", sans-serif; font-size: 1.13rem;
    color: var(--dark); background: #fff;
    outline: none; transition: border-color .15s ease, box-shadow .15s ease;
    -webkit-appearance: none; appearance: none;
  }
  .search-wrap input::-webkit-search-cancel-button { display: none; }
  .search-wrap input:focus { border-color: var(--secondary); box-shadow: 0 0 0 3px rgba(40,75,99,.12); }
  .search-wrap input::placeholder { color: #b0b8bf; }
  .search-wrap .search-clear {
    position: absolute; right: 12px; top: 50%; transform: translateY(-50%);
    background: none; border: none; cursor: pointer; color: var(--muted);
    font-size: 1.38rem; line-height: 1; padding: 4px; display: none;
  }
  .search-wrap .search-clear:hover { color: var(--secondary); }
  .search-count {
    display: none; font-size: 0.97rem; color: var(--muted);
    margin: 8px 0 0 2px;
  }
  .search-count strong { color: var(--secondary); }
  .search-no-result {
    display: none; text-align: center; padding: 40px 0;
    color: var(--muted); font-size: 1.12rem;
  }
  section.search-hidden { display: none; }
  a.card.search-hidden { display: none; }
  .quicknav.search-active { display: none; }

  /* 카테고리 빠른 탐색 */
  .quicknav {
    display: flex; flex-wrap: wrap; gap: 7px;
    padding: 16px 0 12px;
    border-bottom: 1px solid var(--line);
    margin-bottom: 4px;
  }
  .quicknav a {
    font-size: 0.94rem; font-weight: 600;
    color: var(--secondary);
    background: #fff;
    border: 1px solid #cfdae1;
    border-radius: 999px;
    padding: 4px 14px;
    text-decoration: none;
    transition: background .12s ease, border-color .12s ease, color .12s ease;
    white-space: nowrap;
  }
  .quicknav a:hover {
    background: var(--secondary);
    color: #fff;
    border-color: var(--secondary);
  }
</style>
</head>
<body>
<div class="wrap">
"""

def _make_head(build_date: str) -> str:
    return _HEAD_TMPL.replace("__BUILD_DATE__", build_date)

FOOTER = """
  <footer>
    LLM Wiki — Dentistry · <strong>자동 생성</strong> 색인 (scripts/build-interactives-index.py).
    새 도구는 <code>interactives/</code>에 frontmatter(<code>category:</code> 포함)와 함께 떨구면 빌드가 카드를 만듭니다.
    · <a href="../">← 위키 홈</a>
  </footer>
</div>
<script>
(function () {
  var input = document.getElementById('toolSearch');
  var clearBtn = document.getElementById('searchClear');
  var noResult = document.getElementById('searchNoResult');
  var countEl = document.getElementById('searchCount');
  var quicknav = document.querySelector('.quicknav');

  function filter(q) {
    var term = q.trim().toLowerCase();
    clearBtn.style.display = term ? 'block' : 'none';
    if (quicknav) quicknav.classList.toggle('search-active', !!term);
    var matchCount = 0;
    document.querySelectorAll('section[id^="cat-"]').forEach(function (sec) {
      var secVisible = false;
      sec.querySelectorAll('a.card').forEach(function (card) {
        var title = card.querySelector('.t');
        var text = title ? title.textContent.toLowerCase() : '';
        var match = !term || text.includes(term);
        card.classList.toggle('search-hidden', !match);
        if (match) { secVisible = true; matchCount++; }
      });
      sec.classList.toggle('search-hidden', !secVisible);
    });
    if (term) {
      countEl.style.display = 'block';
      countEl.innerHTML = '<strong>' + matchCount + '개</strong> 도구 일치';
      noResult.style.display = matchCount === 0 ? 'block' : 'none';
    } else {
      countEl.style.display = 'none';
      noResult.style.display = 'none';
    }
  }

  input.addEventListener('input', function () { filter(this.value); });
  clearBtn.addEventListener('click', function () {
    input.value = '';
    filter('');
    input.focus();
  });
})();

// ── 신규 카드 7일 반전 ──
// data-date(YYYY-MM-DD)가 오늘 기준 7일 이내면 .card-new 추가
(function () {
  var now = new Date();
  now.setHours(0, 0, 0, 0);
  var msPerDay = 86400000;
  document.querySelectorAll('a.card[data-date]').forEach(function (card) {
    var d = new Date(card.dataset.date);
    if (!isNaN(d.getTime()) && (now - d) / msPerDay <= 7) {
      card.classList.add('card-new');
    }
  });
})();
</script>
</body>
</html>
"""


def main():
    tools = collect()
    total = len(tools)

    # 카테고리별 그룹핑, 그룹 내 date 내림차순 (동률은 파일명 내림차순)
    by_cat = {}
    for t in tools:
        by_cat.setdefault(t["category"], []).append(t)
    for items in by_cat.values():
        items.sort(key=lambda x: (x["date"], x["file"]), reverse=True)

    weekly = [(k, l) for k, l in CATEGORIES if k == "weekly-card"]
    other_cats = [(k, l) for k, l in CATEGORIES if k != "weekly-card"]
    order = other_cats + [(FALLBACK_KEY, FALLBACK_LABEL)] + weekly
    sections = []
    for key, label in order:
        if by_cat.get(key):
            sections.append(render_section(key.lstrip('_'), label, by_cat[key]))

    # quicknav: 실제 카드가 있는 카테고리만 포함
    populated = [(k, l) for k, l in order if by_cat.get(k)]
    quicknav = render_quicknav(populated)

    header = (
        f'  <header>\n'
        f'    <h1>🦷 Interactive Tools <span class="count">{total}</span></h1>\n'
        f'    <p class="sub">LLM Wiki 치과학 — chairside 계산기·의사결정 트리·시뮬레이터 모음. '
        f'모든 도구는 wiki 근거에 연결된 자체완결 HTML입니다. 경로: <code>/interactives/</code></p>\n'
        f'  </header>'
    )

    searchbar = render_searchbar()
    build_date = date.today().strftime("%Y%m%d")
    out = _make_head(build_date) + header + "\n\n" + searchbar + "\n\n" + quicknav + "\n\n" + "\n\n".join(sections) + "\n" + FOOTER
    OUT.write_text(out, encoding="utf-8")
    print(f"[build-interactives-index] {total} tools → {OUT.relative_to(ROOT)}")

    # 미분류 경고 (빌드 실패는 아님 — visibility 신호)
    misc = by_cat.get(FALLBACK_KEY, [])
    if misc:
        print(f"  WARNING: {len(misc)} tool(s) without valid category → '기타·미분류':", file=sys.stderr)
        for t in misc:
            print(f"    - {t['file']}", file=sys.stderr)


if __name__ == "__main__":
    main()
