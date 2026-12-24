#!/usr/bin/env python3
"""
source-fidelity-check.py — compare an ingested page with the original paper.

Usage:
    python3 scripts/source-fidelity-check.py <stem> [<stem> ...] [--new] [--json]

lint.py checks the FORMAT of a page. This script checks its CONTENT against the held
artifact (papers/{stem}.pdf or .txt), for both sources/{stem}.md and wiki/**/{stem}.md.

ERROR (exit 1; ingest-one.py --finish stops):
    DOI       page DOI is absent from the original, which prints a different one
              (or the two tiers disagree)
    TITLE     page title is not the title printed in the original
    AUTHOR    first author's name is not in the original
    NUMBER    a key number in the three-line summary (either language) is not in the original
  only with --new (pages written from 2026-12-23 on; --finish always uses it):
    QUOTE     `## Key Quotes` missing or too short, or a quote is not in the original
    ABSTRACT  abstract-only page has mechanism/clinical-guidance sections, or a very short
              artifact is not marked `full_text: false`

WARN (never blocks):
    NUMBER    a number elsewhere on the page is not in the original
    CLAIM     first/largest/longest or equivalent/non-inferior wording the original lacks
    QUOTE     quote too long, wrong page number, or summary numbers without a quote
    INFER     advice on an abstract-only page without an inference label
    META      the held .txt does not print title / author / DOI, so they cannot be checked here
              (an ERROR with --new: add the TITLE: / AUTHORS: / DOI: header lines)
    TEXT      the original has no readable text: nothing could be checked, read the pages
              (an empty .txt is an ERROR with --new: there is no original to check against)

Line markers (put them on the same line):
    [calc]  / [계산]   the number is our own arithmetic    -> NUMBER skipped
    [inference] / [추론]  the statement is ours, not the paper's -> CLAIM / INFER skipped

What it cannot see: a number that is in the paper but means something else (e.g. BDI =
depression scale, read as bruxism severity). A pass is not proof that the page is right.
"""
import json
import re
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
MIN_TEXT = 1500          # below this the PDF is treated as having no text layer
ABSTRACT_TEXT = 5000     # below this an artifact is abstract-sized
MIN_QUOTES, MIN_QUOTES_ABSTRACT, MAX_QUOTE_WORDS = 3, 2, 25

CALC = re.compile(r"\[(calc|계산)\]|\b(derived|computed by us|our (own )?calculation|back-calculated)\b|직접 계산|계산값|환산", re.I)
OTHER_STUDY = re.compile(r"\b([A-Z][\w'’-]+)(?: et al\.?)?,? \(?((?:19|20)\d\d)\b")
INFER = re.compile(r"\[(inference|추론)\]|wiki inference|our inference|위키의 (추론|해석|제안)", re.I)
SKIP_SECTION = re.compile(
    r"why ingested|related|relation to|document information|glossary|key quotes|references|"
    r"evidence map|comparison with held|interactive", re.I)
SUMMARY_SECTION = re.compile(r"three[\s-]?line summary|세\s?줄\s?요약", re.I)
ABSTRACT_BAN = re.compile(
    r"mechanism|clinical|protocol|decision|guidance|\bSOP\b|기전|임상|프로토콜|권고|적용", re.I)
ADVICE = re.compile(r"\bshould\b|\brecommend|\bmust\b|\bprefer(red)?\b|권장|권고|해야 (한다|함|하)|바람직", re.I)

# wording on the page -> wording that would justify it in the original
CLAIMS = [
    ("first", re.compile(
        r"\b(the|is|are|as) first (?!(molar|premolar|author|line|year|month|week|stage|phase|visit|"
        r"step|choice|surgery|implant|time|two|three|four|few|day|and|group|quadrant|generation))"
        r"|^\W*first[- ](?!(molar|premolar|author|line|year|month|week|stage|phase|visit|step|choice))"
        r"(\w+[- ]){0,5}(study|review|trial|sr\b|rct|report|evidence|meta|comparison|cohort|direct)"
        r"|최초(?!\s?(내원|방문|진단|감염|치료|골|접촉|시술))", re.I),
     re.compile(r"\bfirst\b.{0,120}\b(study|studies|review|trial|report|investigat|time|attempt|meta|to )"
                r"|no (previous|prior|other|published) |never been|not (yet )?been|lack(ing)? of|novel", re.I)),
    ("largest/longest", re.compile(
        r"\b(largest|longest)\b.{0,40}\b(study|stud|review|trial|cohort|sample|series|follow|dataset|"
        r"meta|published|single|prospective|evidence)|최대 규모|최장", re.I),
     re.compile(r"\b(largest|longest|biggest)\b", re.I)),
    ("equivalent/non-inferior", re.compile(
        r"\bequivalen(t|ce)\b|\bnon-?inferior|(?<!비)동등(?!하게 배분)|비열등", re.I),
     re.compile(r"equivalen|non-?\s?inferior|comparable|as effective as|equally|similar", re.I)),
]


# ── text helpers ─────────────────────────────────────────────────────────────
def fold(s: str) -> str:
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    return (s.replace("ø", "o").replace("Ø", "O").replace("ł", "l").replace("Ł", "L")
             .replace("ı", "i").replace("ß", "ss").replace("đ", "d"))


def squash(s: str) -> str:
    return re.sub(r"[^a-z0-9가-힣]", "", fold(unicodedata.normalize("NFKC", s)).lower())


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKC", s)
    s = re.sub(r"[‐‑‒–—−]", "-", s)
    s = re.sub(r"(?<![\d.,])0,(?=\d{1,4}(?![\d,]))", "0.", s)  # decimal comma: 0,587
    return re.sub(r"(?<=\d)[·∙•](?=\d)", ".", s)


def read_original(path: Path) -> list[str]:
    """Pages of the original (a .txt artifact is one page)."""
    if path.suffix == ".txt":
        return [path.read_text(encoding="utf-8", errors="replace")]
    exe = shutil.which("pdftotext") or "/opt/homebrew/bin/pdftotext"
    if Path(exe).exists():
        r = subprocess.run([exe, "-enc", "UTF-8", str(path), "-"], capture_output=True)
        if r.returncode == 0:
            return r.stdout.decode("utf-8", "replace").rstrip("\f").split("\f")
    import pypdf
    return [p.extract_text() or "" for p in pypdf.PdfReader(str(path)).pages]


NUM = re.compile(r"(?<![\w.])\.?\d[\d,]*(?:\.\d+)?")


_ONES = {w: i for i, w in enumerate(
    "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
    "seventeen eighteen nineteen".split())}
_TENS = {w: 10 * i for i, w in enumerate("twenty thirty forty fifty sixty seventy eighty ninety".split(), 2)}
_WORD = "|".join([*_TENS, *_ONES])


def spelled_numbers(text: str) -> set[float]:
    """"One hundred and forty" -> 140, "eighty percent" -> 80."""
    out = set()
    for m in re.finditer(rf"\b(?:(?:{_WORD}|hundred|thousand|and)[\s-]+)*(?:{_WORD}|hundred|thousand)\b", text, re.I):
        total = cur = 0
        for w in re.findall(r"[a-z]+", m.group().lower()):
            if w == "hundred":
                cur = max(cur, 1) * 100
            elif w == "thousand":
                total, cur = total + max(cur, 1) * 1000, 0
            elif w != "and":
                cur += _ONES.get(w, 0) + _TENS.get(w, 0)
        out.add(float(total + cur))
    return out


class Numbers(set):
    """Numbers printed in a text, plus table cells that extraction glued together ("68.7716.997.2")."""
    glued = ""

    def has_glued(self, v: float, dec: int) -> bool:
        s = f"{v:.{dec}f}"
        return len(s.replace(".", "")) >= 2 and s in self.glued


def original_numbers(text: str) -> "Numbers":
    t = norm(text)
    out = Numbers(spelled_numbers(t))
    out.glued = " ".join(x for x in re.findall(r"[\d.*]{6,}", t) if x.count(".") > 1 or len(x) > 7)
    variants = [t, re.sub(r"(?<=\d) ?\. ?(?=\d)", ".", t),       # "0 .74"
                re.sub(r"(?<=\d)[\s,](?=\d{3}(?!\d))", "", t),    # "1 200"
                re.sub(r"(?<=\d),(?=\d{1,2}(?!\d))", ".", t),     # "0,05"
                re.sub(r"(?<=[A-Za-z])(?=\d)", " ", t),           # "of30"
                re.sub(r"(?<=\d)-?\n(?=\d)", "", t)]
    for v in variants:
        for m in re.finditer(r"\.?\d[\d,]*(?:\.\d+)?", v):
            try:
                out.add(float(m.group().replace(",", "").rstrip(".")))
            except ValueError:
                pass
    return out


def key_numbers(line: str):
    """(printed, value, decimals) for numbers specific enough to be checked."""
    t = re.sub(r"\[\[.*?\]\]|https?://\S+|10\.\d{4,}/\S+|`[^`]*`", " ", line)
    t = re.sub(r"(?<=\d)[·∙•](?=\d)", " · ", t)                       # "7·14일" is a list
    t = norm(t)
    t = re.sub(r"\d+\s?\(\d+\):\s?\d+(-\d+)?", " ", t)               # journal volume(issue):pages
    t = re.sub(r"(?<![\d.])(19|20)\d\d[./]\d{1,2}([./]\d{1,2})?(?![\d%])", " ", t)   # dates
    for m in NUM.finditer(t):
        s = m.group().rstrip(",")
        after = t[m.end():m.end() + 8]
        if re.match(r"[A-Za-z]{0,2}\d|[xX]\b", after) and not re.match(r"[xX]\b", after):
            continue                                   # part of a code such as 3Y5
        try:
            v = float(s.replace(",", ""))
        except ValueError:
            continue
        big = re.match(r"\s?(만|천|억)(?=\s?(명|회|개|원|건|례|번|주기|사이클))|\s?(M)(?=[- ]?(cycle|load))", after)
        if big:
            unit = big.group(1) or "M"
            v *= {"천": 1e3, "만": 1e4, "억": 1e8, "M": 1e6}[unit]
            yield s + unit, v, 0, False
            continue
        dec = len(s.split(".")[1]) if "." in s else 0
        pct = bool(re.match(r"\s?(%|percent|퍼센트)", after)) or bool(
            re.match(r"\s?(-|~|to|and|,|/|→|vs\.?)\s?[\d.]+\s?%", t[m.end():m.end() + 16]))
        if dec == 0 and not pct and (v < 100 or 1900 <= v <= 2035):
            continue
        if v in (95, 99, 100) and pct:
            continue                                   # CI levels, "100%"
        yield s + ("%" if pct else ""), v, dec, pct


def supported(v: float, dec: int, pct: bool, nums: "Numbers") -> bool:
    if v in nums or nums.has_glued(v, dec):
        return True
    half = 0.5 * 10 ** -dec + 1e-9
    for n in nums:
        if n != int(n) and (abs(n - v) <= half or int(n * 10 ** dec) == round(v * 10 ** dec)):   # rounded or cut
            return True
        if pct and (abs(n * 100 - v) <= half or abs(100 - n - v) <= 1e-6):
            return True                                # 0.327 -> 32.7%, complement
    return (not pct and dec >= 2 and v < 1 and any(abs(n / 100 - v) < 1e-9 for n in nums))


def derived_on_line(v: float, dec: int, pct: bool, line: str, nums: set[float]) -> bool:
    """Worked out from two counts on the same line, both in the paper: 67 of 119 -> 56.3%, 57 + 56 -> 113."""
    ints = sorted({float(x.replace(",", "")) for x in re.findall(r"(?<![\d.])\d[\d,]*(?![\d.]*\s?%)(?!\.\d)", norm(line))
                   if x.replace(",", "").isdigit() and supported(float(x.replace(",", "")), 0, False, nums)})
    if not pct:
        return dec == 0 and any(a + b == v for i, a in enumerate(ints) for b in ints[i:] if a and b)
    half = 0.5 * 10 ** -dec + 1e-9
    return any(b and a <= b and abs(100 * a / b - v) <= half for a in ints for b in ints)


# ── page helpers ─────────────────────────────────────────────────────────────
def split_page(text: str):
    m = re.match(r"^---\n(.*?)\n---\n?(.*)", text, re.S)
    fm, body = (m.group(1), m.group(2)) if m else ("", text)
    f: dict[str, str] = {}
    key = None
    for ln in fm.splitlines():
        kv = re.match(r"^(\w+):\s*(.*)$", ln)
        if kv:
            key = kv.group(1)
            f[key] = kv.group(2).strip().strip("\"'")
        elif key and re.match(r"^\s*-\s+\S", ln):
            f[key] = (f[key] + "; " if f[key] else "") + re.sub(r"^\s*-\s+", "", ln).strip("\"' ")
    offset = text[: len(text) - len(body)].count("\n")
    return f, body, offset


def sections(body: str, offset: int):
    """(section title, line number, line)."""
    sec = ""
    for i, ln in enumerate(body.splitlines(), offset + 1):
        if re.match(r"^##\s", ln):
            sec = ln.lstrip("# ").strip()
        elif not ln.startswith("#"):
            yield sec, i, ln


def find_original(fields: dict, stem: str, papers: Path) -> Path | None:
    for k in ("text_path", "pdf_path"):
        if fields.get(k):
            p = papers / Path(fields[k]).name
            if p.exists():
                return p
    for ext in (".txt", ".pdf"):
        if (papers / f"{stem}{ext}").exists():
            return papers / f"{stem}{ext}"
    return None


# ── checks ───────────────────────────────────────────────────────────────────
def check_meta(f: dict, text: str, sq: str, is_pdf: bool):
    head = text[:9000] if is_pdf else text[:1500]       # further down a .txt, DOIs belong to the references
    err, warn = [], []
    doi = re.search(r"10\.\d{4,}/[^\s\"'<>]+", f.get("doi", ""))
    if doi:
        d = squash(doi.group())
        if d not in sq:
            printed = re.findall(r"10\.\d{4,9}/[^\s\"'<>,;]+", head)
            if printed:
                err.append(f"DOI {doi.group()} is not in the original, which prints {printed[0]}")
            else:
                warn.append(f"DOI {doi.group()} is not printed in the original: confirm it elsewhere")
    title = f.get("title", "")
    if title and re.search(r"[A-Za-z]{4}", title):
        core = squash(title)
        if core not in sq and core[: max(40, len(core) // 2)] not in sq:
            words = [w for w in re.findall(r"[a-z0-9]{4,}", fold(title).lower())]
            hs = squash(text[:15000])
            hit = sum(w in hs for w in words) / max(1, len(words))
            msg = f"TITLE \"{title[:80]}\" is not the printed title ({hit:.0%} of its words are near the start)"
            hangul = len(re.findall(r"[가-힣]", text[:15000])) > 1500          # page translated the title
            (err if hit < 0.6 and is_pdf and not hangul else warn).append(msg)
    a = re.split(r",|;|&|\band\b|\bet al", f.get("authors", "").lstrip("["))[0]
    toks = re.findall(r"[^\W\d_]{2,}", a)                           # "Ho JCY": surname Ho, initials JCY
    names = [fold(w).lower() for w in toks if not w.isupper()] or [fold(w).lower() for w in toks]
    if names:
        h = fold(unicodedata.normalize("NFKC", text)).lower()
        hs = squash(text[:20000])
        if not any(re.search(rf"\b{re.escape(w)}" + (r"(?![a-z])" if len(w) < 3 else ""), h) or (len(w) > 5 and w in hs) for w in names):
            # PMC body text often carries no author list; then the name cannot be checked here
            body_author = re.search(r"association|organi[sz]ation|federation|academy|society|ministry|clinic|"
                                    r"committee|council|anonymous|협회|학회|보건|정부|식약", a, re.I)
            listed = not body_author and (is_pdf or re.search(r"^\W*authors?\b.{0,3}:", text[:3000], re.I | re.M))
            (err if listed else warn).append(f"AUTHOR first author \"{a.strip()}\" is not in the original"
                                             + ("" if listed else " (organisation, or no author list there): confirm it elsewhere"))
    if len(warn) > 1:
        warn = ["META " + " / ".join(w.split(":")[0] if w.startswith("DOI") else w for w in warn)]
    return err, warn


def check_quotes(body: str, offset: int, pages: list[str], abstract: bool, summary_nums):
    err, warn, quotes = [], [], []
    rows = [(i, ln) for s, i, ln in sections(body, offset) if re.search("key quotes", s, re.I)]
    sq_pages = [squash(norm(p)) for p in pages]
    joined = "".join(sq_pages)
    for i, ln in rows:
        m = re.match(r'^\s*[-*]\s+["“](.+)["”]\s*(?:[-–—]+\s*(.*))?$', ln)
        if not m:
            continue
        q, loc = m.group(1), m.group(2) or ""
        quotes.append(q)
        parts = [squash(norm(x)) for x in re.split(r"\[?(?:…|\.\.\.)\]?", q)]
        if any(len(x) < 8 for x in parts) or not all(x in joined for x in parts):
            err.append(f"QUOTE line {i}: not found word for word in the original: \"{q[:70]}\"")
            continue
        pm = re.search(r"\bp(?:age)?\.?\s*(\d+)", loc)
        if len(pages) > 1:
            real = [n + 1 for n, p in enumerate(sq_pages) if parts[0] in p]
            if real and (not pm or int(pm.group(1)) not in real):
                warn.append(f"QUOTE line {i}: this text is on PDF p. {real[0]}, page says \"{loc or 'nothing'}\"")
        if len(q.split()) > MAX_QUOTE_WORDS:
            warn.append(f"QUOTE line {i}: {len(q.split())} words; keep the clause with the number (max {MAX_QUOTE_WORDS})")
    need = MIN_QUOTES_ABSTRACT if abstract else MIN_QUOTES
    if len(quotes) < need:
        err.append(f"QUOTE `## Key Quotes` has {len(quotes)} quote(s), needs {need}: - \"words from the paper\" — p. N")
    elif summary_nums:
        qn = original_numbers(" ".join(quotes))
        left = [s for s, v, d, p in summary_nums if not supported(v, d, p, qn)]
        if left:
            warn.append("QUOTE summary numbers without a quote: " + ", ".join(dict.fromkeys(left)))
    return err, warn


def cites_other(line: str, f: dict) -> bool:
    """The line quotes another study's result ("contrast to Soares 2025 (77.8% ...)")."""
    own = squash(f.get("authors", ""))
    return any(squash(n) not in own for n, _ in OTHER_STUDY.findall(line)
               if n.lower() not in MONTHS and len(n) > 2)


MONTHS = set("january february march april may june july august september october november december "
             "since until from between through early late in to jan feb mar apr jun jul aug sep sept oct nov dec "
             "published pubmed medline embase scopus cochrane version prisma guideline guidelines".split())


def check_page(path: Path, tier: str, text: str, pages, sq, nums, new: bool, is_pdf: bool):
    raw = path.read_text(encoding="utf-8")
    f, body, off = split_page(raw)
    err, warn = check_meta(f, text, sq, is_pdf)
    if new and not is_pdf and any(w.startswith(("META", "DOI")) or "no author list there" in w for w in warn):
        err.append("META papers/*.txt must start with TITLE: / AUTHORS: / DOI: lines from PubMed, "
                   "otherwise title, authors and DOI cannot be compared")
    abstract = f.get("full_text", "").lower() == "false"
    summary_nums, seen, soft = [], set(), []
    flat = norm(text)
    for sec, i, ln in sections(body, off):
        if not ln.strip() or SKIP_SECTION.search(sec) or "[[" in ln:
            continue
        in_sum = bool(SUMMARY_SECTION.search(sec))
        if not CALC.search(ln):
            for s, v, d, p in key_numbers(ln):
                if in_sum:
                    summary_nums.append((s, v, d, p))
                if not supported(v, d, p, nums) and not derived_on_line(v, d, p, ln, nums) and (s, in_sum) not in seen:
                    seen.add((s, in_sum))
                    if in_sum and not cites_other(ln, f):
                        err.append(f"NUMBER line {i}: {s} is not in the original")
                    else:
                        soft.append(f"{s} (line {i})")
        if not INFER.search(ln):
            for name, pat, ok in CLAIMS:
                if pat.search(ln) and not ok.search(flat):
                    warn.append(f"CLAIM line {i}: \"{name}\" wording, the original has none")
            if new and abstract and ADVICE.search(ln) and not re.search("inference|추론", sec, re.I):
                warn.append(f"INFER line {i}: advice on an abstract-only page; if it is ours, mark it [inference]/[추론]")
    if soft:
        warn.append("NUMBER not in the original: " + ", ".join(soft))
    if new:
        if abstract:
            for h in re.findall(r"^##\s+(.+)$", body, re.M):
                if ABSTRACT_BAN.search(h):
                    err.append(f"ABSTRACT section \"{h}\" is not allowed on an abstract-only page; use `## Wiki Inference`")
        elif len(text) < ABSTRACT_TEXT:
            err.append(f"ABSTRACT the original has only {len(text)} characters: set `full_text: false` and use the short template")
        if tier == "S":
            e, w = check_quotes(body, off, pages, abstract, summary_nums)
            err += e
            warn += w
    return f, err, warn


def check(stem: str, new: bool = False, root: Path = REPO, papers: Path | None = None,
          pages: list[str] | None = None, is_pdf: bool = True) -> dict:
    """{'error': [...], 'warn': [...]} for both tiers of one paper."""
    papers = papers or REPO / "papers"
    src = root / "sources" / f"{stem}.md"
    files = [("S", src)] if src.exists() else []
    files += [("W", p) for p in sorted((root / "wiki").rglob(f"{stem}.md"))]
    if not files:
        return {"error": [f"no page found for {stem}"], "warn": []}
    if pages is None:
        art = find_original(split_page(files[0][1].read_text(encoding="utf-8"))[0], stem, papers)
        if art is None:
            return {"error": [], "warn": ["TEXT no original in papers/: nothing could be checked"]}
        pages, is_pdf = read_original(art), art.suffix == ".pdf"
    text = "\n".join(pages)
    if len(re.sub(r"\s", "", text)) < 300:
        msg = f"TEXT the held original is empty ({len(text.strip())} characters): get it again before writing the page"
        return {"error": [msg] if new and not is_pdf else [], "warn": [] if new and not is_pdf else [msg]}
    # scanned PDF, or a font without a usable character map
    readable = len(re.findall(r"\b(the|and|of|in|with|for|was|were)\b", text, re.I)) * 100 + len(re.findall(r"[가-힣]", text)) * 5
    if is_pdf and (len(text.strip()) < MIN_TEXT or readable < 0.15 * len(text)):
        return {"error": [], "warn": [
            f"TEXT the PDF text cannot be read ({len(text.strip())} characters): read the page images and compare by hand"]}
    sq, nums = squash(text), original_numbers(text)
    out: dict[str, list[str]] = {"error": [], "warn": []}
    dois = {}
    for tier, p in files:
        f, e, w = check_page(p, tier, text, pages, sq, nums, new, is_pdf)
        label = str(p.relative_to(root))
        out["error"] += [f"{label}: {x}" for x in e]
        out["warn"] += [f"{label}: {x}" for x in w]
        dois[tier] = squash(f.get("doi", ""))
    if len(set(dois.values()) - {"", "null", "none", "na"}) > 1:
        out["error"].append("DOI differs between sources/ and wiki/")
    return out


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        return 2
    new, bad, res = "--new" in sys.argv, False, {}
    for stem in args:
        r = res[stem] = check(stem, new=new)
        bad |= bool(r["error"])
        if "--json" not in sys.argv:
            print(f"{'❌' if r['error'] else '⚠️ ' if r['warn'] else '✅'} {stem}")
            for x in r["error"]:
                print(f"   ERROR {x}")
            for x in r["warn"]:
                print(f"   warn  {x}")
    if "--json" in sys.argv:
        print(json.dumps(res, ensure_ascii=False, indent=1))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
