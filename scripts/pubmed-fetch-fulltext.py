#!/usr/bin/env python3
"""PMID -> PMC full text -> papers/{stem}.txt  (ingest-paper Step 1-T prep).

Usage:  python3 scripts/pubmed-fetch-fulltext.py <PMID> [<PMID> ...]

For each PMID with a PMC record, writes the JATS body as plain text to
papers/{stem}.txt (stem = firstauthor-year-first-5-title-words). PMIDs without a
PMC record get no file (build an abstract-only .txt by hand; see INGEST.md
Step 1-T full_text: false). A manifest of pmid/pmcid/doi/stem/body_len is written
to /tmp/pubmed-stems/manifest.json. Read-only against NCBI (E-utilities, PMC ID
converter); does not touch sources/, wiki/ or git.
"""
import urllib.request, urllib.parse, ssl, json, re, sys, os, time
from pathlib import Path
from xml.etree import ElementTree as ET

CTX = ssl.create_default_context()
UA = {"User-Agent": "Mozilla/5.0 (llm-wiki)"}
# 리포 루트 기준 경로 — Mac 체크아웃(/Users/.../llm-wiki)과 클라우드 체크아웃 모두에서 동작
REPO = Path(__file__).resolve().parent.parent
PAPERS = str(REPO / "papers")
SOURCES = REPO / "sources"
OUTDIR = "/tmp/pubmed-stems"
EMAIL = "aramid@naver.com"  # NCBI E-utilities contact (same as scripts/fetch-oa.py)


def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=90, context=CTX).read()


def slugify_title(title, n=5):
    words = re.findall(r"[A-Za-z0-9]+", (title or "").lower())
    return "-".join(words[:n]) or "untitled"


def make_stem(meta):
    author = (meta.get("sortfirstauthor") or "anon").split()
    author = re.sub(r"[^a-z0-9]", "", (author[0].lower() if author else "anon"))
    year = (meta.get("pubdate") or "")[:4] or "0000"
    return f"{author}-{year}-{slugify_title(meta.get('title', ''))}"


def txt(e, skip=()):
    if not skip:
        return "".join(e.itertext())
    parts = [e.text or ""]
    for c in e:
        if c.tag not in skip:
            parts.append(txt(c, skip))
        parts.append(c.tail or "")
    return "".join(parts)


def stem_owner_pmid(stem):
    """이미 그 stem을 쓰는 논문의 PMID (papers/{stem}.txt 헤더 또는 sources/{stem}.md frontmatter). 없으면 None."""
    t = Path(PAPERS) / (stem + ".txt")
    if t.exists():
        m = re.search(r"^ID\[pmid\]: *(\d+)", t.read_text(encoding="utf-8", errors="ignore")[:4000], re.M)
        if m:
            return m.group(1)
        return "?"  # 파일은 있는데 PMID 헤더가 없음 → 다른 논문으로 간주
    s = SOURCES / (stem + ".md")
    if s.exists():
        m = re.search(r'^pmid:\s*"?(\d+)"?', s.read_text(encoding="utf-8", errors="ignore")[:4000], re.M)
        return m.group(1) if m else "?"
    return None


def resolve_stem(stem, pmid, used):
    """stem이 이번 실행 또는 기존 파일에서 다른 PMID에 쓰였으면 덮어쓰지 않고 -pmid{PMID}를 붙인다.
    같은 PMID 재수집은 같은 stem 유지(덮어쓰기)."""
    owner = used.get(stem) or stem_owner_pmid(stem)
    if owner is None or owner == pmid:
        return stem, False
    return f"{stem}-pmid{pmid}", True


def jats_to_text(root):
    out = []
    art = root.find('.//article')
    if art is None:
        art = root
    out.append("TITLE: " + txt(art.find('.//article-title')))
    authors = []
    for c in art.findall('.//contrib'):
        sn = c.find('.//surname'); gn = c.find('.//given-names')
        if sn is not None:
            authors.append((txt(sn) + (" " + txt(gn) if gn is not None else "")).strip())
    out.append("AUTHORS: " + ", ".join(authors))
    j = art.find('.//journal-title')
    out.append("JOURNAL: " + (txt(j) if j is not None else ""))
    for k in art.findall('.//article-id'):
        out.append(f"ID[{k.get('pub-id-type')}]: {txt(k)}")
    out.append("")
    ab = art.find('.//abstract')
    if ab is not None:
        out.append("## ABSTRACT")
        for el in ab:
            t = txt(el).strip()
            if t:
                out.append(t)
        out.append("")
    body = art.find('.//body')
    if body is None:
        return "\n".join(out)
    for sec in body.findall('sec'):
        render_sec(sec, out, 2)
    # 섹션 밖(본문 직속·floats-group)의 문단·표·그림 — 빠뜨리면 표 수치를 원문과 대조할 수 없다
    loose = ET.Element('sec')
    loose.extend([c for c in body if c.tag != 'sec'])
    for fg in art.findall('.//floats-group'):
        loose.extend(list(fg))
    render_sec(loose, out, 2)
    return "\n".join(out)


def render_sec(sec, out, level):
    title = sec.find('title')
    if title is not None and txt(title).strip():
        out.append("#" * level + " " + txt(title).strip())
        out.append("")
    for child in sec:
        tag = child.tag
        if tag == 'title':
            continue
        elif tag == 'sec':
            render_sec(child, out, min(level + 1, 6))
        elif tag in ('p', 'list', 'statement', 'disp-quote', 'boxed-text'):
            # 문단 안에 든 표·그림은 따로 뽑는다 — 그대로 이어 붙이면 셀 숫자가 "17.618.93"처럼 붙어버린다
            inner = [e for e in child.iter() if e.tag in ('table-wrap', 'fig')]
            t = txt(child, skip=('table-wrap', 'fig')).strip()
            if t:
                out.append(t)
                out.append("")
            if inner:
                box = ET.Element('sec')
                box.extend(inner)
                render_sec(box, out, level)
        elif tag == 'table-wrap':
            cap = child.find('caption')
            if cap is not None and txt(cap).strip():
                out.append("[TABLE] " + txt(cap).strip())
            tb = child.find('.//table')
            if tb is not None:
                for row in tb.iter('tr'):
                    cells = [txt(c).strip() for c in row if c.tag in ('td', 'th')]
                    if any(cells):
                        out.append(" | ".join(cells))
            out.append("")
        elif tag == 'fig':
            cap = child.find('caption')
            if cap is not None and txt(cap).strip():
                out.append("[FIGURE] " + txt(cap).strip())
                out.append("")


def main(pmids):
    os.makedirs(OUTDIR, exist_ok=True)
    ids = ",".join(pmids)
    res = json.loads(get(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&retmode=json&id={ids}&tool=llm-wiki&email={EMAIL}"))["result"]
    u = f"https://pmc.ncbi.nlm.nih.gov/tools/idconv/api/v1/articles/?tool=llm-wiki&email={EMAIL}&ids={ids}&format=json"
    conv = {str(r.get("pmid")): {"pmcid": r.get("pmcid"), "doi": r.get("doi")} for r in json.loads(get(u)).get("records", [])}
    manifest = []
    used = {}  # 이번 실행에서 쓴 stem → pmid
    for pmid in pmids:
        d = res.get(pmid) or {}
        c = conv.get(pmid, {})
        base = make_stem(d)
        stem, collided = resolve_stem(base, pmid, used)
        if collided:
            print(f"  [warn] stem collision: {base} already belongs to another paper -> using {stem} (rename before ingest)")
        used[stem] = pmid
        pid = c.get("pmcid")
        body_len = 0
        if pid:
            x = get(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={pid}&rettype=xml&tool=llm-wiki&email={EMAIL}")
            root = ET.fromstring(x)
            text = jats_to_text(root)
            body = root.find('.//body')
            body_len = len("".join(body.itertext())) if body is not None else 0
            with open(os.path.join(PAPERS, stem + ".txt"), "w") as f:
                f.write(text)
        manifest.append({
            "pmid": pmid, "pmcid": pid, "doi": c.get("doi"), "stem": stem, "stem_collision": collided,
            "title": d.get("title", ""), "authors": d.get("sortfirstauthor", ""),
            "journal": d.get("source", ""), "year": (d.get("pubdate") or "")[:4],
            "date": d.get("pubdate", ""), "body_len": body_len,
        })
        print(f"{pmid} {stem}  pmcid={pid} body={body_len}")
        time.sleep(0.4)
    with open(os.path.join(OUTDIR, "manifest.json"), "w") as f:
        json.dump(manifest, f, indent=2)


if __name__ == "__main__":
    main(sys.argv[1:])
