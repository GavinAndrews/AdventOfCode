"""Build the Advent of Code journey site into docs/ (served by GitHub Pages).

    python tools/site/build_site.py

What goes in, for every YYYY/dayNN folder:
  * notes.md            the approach, written by hand (see notes_format below)
  * the solution files  .py, .kt, .ipynb next to it, shown as code
  * the visualisation   visualisation/<page>.html, copied whole: its example
                        views and the view of the real input (see
                        public_visualisation)
  * the title           the "--- Day N: Title ---" line of dayNN.txt
  * the answers         the "Your puzzle answer was" lines of dayNN.txt

What never goes in: input.txt itself, dayNN.txt or any other puzzle text, or a
code file with the input written into it. Advent of Code's author asks that inputs
and puzzle text are not republished, so they stay in the repository only. Each
day page links to adventofcode.com and gives a short synopsis of the puzzle in
my own words instead.

notes_format: notes.md starts with a front-matter block

    ---
    algorithms: bfs, memoisation
    puzzle: A short synopsis of the puzzle, in my own words, on one line.
    ---

whose slugs must be keys of algorithms.ALGORITHMS, then a short Markdown body
(paragraphs, lists, `code`, **bold**, *italic*, [links](url)).
"""
import glob
import html
import json
import os
import re
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(ROOT, "docs")
sys.path.insert(0, HERE)
from algorithms import ALGORITHMS, CATEGORIES  # noqa: E402

LANG = {".py": "Python", ".kt": "Kotlin", ".ipynb": "Jupyter notebook"}
HL = {".py": "python", ".kt": "kotlin", ".ipynb": "python"}
EXAMPLE_KEYS = ["example", "example1", "ex1", "one", "examples", "larger", "example2", "worked"]

esc = html.escape


# ---------------------------------------------------------------- Markdown

def inline(s):
    s = esc(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"(?<![\w*])\*([^*\s][^*]*)\*(?!\w)", r"<i>\1</i>", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', s)
    return s


def markdown(text):
    out, para, items, kind = [], [], [], None

    def flush():
        nonlocal para, items, kind
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>")
        if items:
            out.append(f"<{kind}>" + "".join(f"<li>{inline(i)}</li>" for i in items) + f"</{kind}>")
        para, items, kind = [], [], None

    for line in text.splitlines():
        s = line.strip()
        m = re.match(r"^([-*]|\d+\.)\s+(.*)", s)
        if not s:
            flush()
        elif s.startswith("#"):
            flush()
            level = min(4, len(s) - len(s.lstrip("#")) + 1)
            out.append(f"<h{level}>{inline(s.lstrip('#').strip())}</h{level}>")
        elif m:
            if para:
                flush()
            k = "ol" if m.group(1)[0].isdigit() else "ul"
            if kind and kind != k:
                flush()
            kind = k
            items.append(m.group(2))
        elif items and line.startswith(("  ", "\t")):
            items[-1] += " " + s
        else:
            if items:
                flush()
            para.append(s)
    flush()
    return "\n".join(out)


def read_notes(path):
    text = open(path, encoding="utf-8").read()
    algos, body, puzzle = [], text, ""
    m = re.match(r"---\s*\n(.*?)\n---\s*\n(.*)", text, re.S)
    if m:
        body = m.group(2)
        for line in m.group(1).splitlines():
            k, _, v = line.partition(":")
            if k.strip() == "algorithms":
                algos = [a.strip() for a in v.split(",") if a.strip()]
            elif k.strip() == "puzzle":
                puzzle = v.strip()
    for a in algos:
        if a not in ALGORITHMS:
            raise SystemExit(f"{path}: unknown algorithm slug {a!r} (add it to tools/site/algorithms.py)")
    return algos, body.strip(), puzzle


# ---------------------------------------------------------------- discovery

def day_info(year, day_dir):
    n = int(os.path.basename(day_dir)[3:])
    puzzle = os.path.join(day_dir, f"day{n:02d}.txt")
    text = open(puzzle, encoding="utf-8").read() if os.path.exists(puzzle) else ""
    m = re.search(r"--- Day \d+: (.*?) ---", text)
    title = m.group(1).strip() if m else f"Day {n}"
    answers = re.findall(r"Your puzzle answer was\s*(.*?)\.?\s*$", text, re.M)
    sources = sorted(f for f in os.listdir(day_dir) if os.path.splitext(f)[1] in LANG and not f.startswith("other_"))
    notes = os.path.join(day_dir, "notes.md")
    algos, body, puzzle = read_notes(notes) if os.path.exists(notes) else ([], "", "")
    viz = [f for f in glob.glob(os.path.join(day_dir, "visualisation", "*.html")) if not f.endswith("template.html")]
    return {"year": year, "day": n, "dir": day_dir, "title": title, "answers": answers, "sources": sources,
            "algorithms": algos, "notes": body, "puzzle": puzzle, "viz": viz[0] if len(viz) == 1 else None,
            "languages": sorted({LANG[os.path.splitext(f)[1]] for f in sources})}


def discover():
    years = {}
    for ydir in sorted(glob.glob(os.path.join(ROOT, "[12][0-9][0-9][0-9]"))):
        year = int(os.path.basename(ydir))
        days = [day_info(year, d) for d in sorted(glob.glob(os.path.join(ydir, "day[0-9][0-9]")))]
        if days:
            years[year] = days
    return years


# ---------------------------------------------------------------- visualisations

EXAMPLES_ONLY = set()  # "YYYY/DD" pages to publish with their examples only


def public_visualisation(info):
    """(page, None, mode) for the visualisation's public copy, or (None, reason, None).

    The user's choice (2026-12-20): every page goes in whole (mode "full"), its
    input view included, since the full problem is often the only interesting
    view; only input.txt as a file stays out. The example-only copy below (mode
    "examples") is kept for a page that should be published without its input view:
    list it in EXAMPLES_ONLY.

    Every page is template.html with /*DATA*/null replaced by a JSON object of
    datasets (example, input, ...). The public copy keeps every test dataset
    and drops only the real input, points "input" at the first example (so the page's own start-up
    code still finds it), hides any "Your input" button and selects the
    example. Then it checks that no run of the real input survives."""
    vdir = os.path.dirname(info["viz"])
    tpl_path = os.path.join(vdir, "template.html")
    if not os.path.exists(tpl_path):
        return None, "no template"
    tpl = open(tpl_path, encoding="utf-8").read()
    page = open(info["viz"], encoding="utf-8").read()
    if f"{info['year']}/{info['day']:02d}" not in EXAMPLES_ONLY:
        return page, None, "full"
    if tpl.count("/*DATA*/null") != 1:
        return None, "template has no single data slot", None
    i = tpl.index("/*DATA*/null")
    data, end = json.JSONDecoder().raw_decode(page, i)
    if isinstance(data, list):
        public = [d for d in data if not (isinstance(d, dict) and d.get("name") == "input")]
        if not public:
            return None, "uses only the real input, and its data holds the input", None
    elif isinstance(data, dict):
        # Pages with an "input" dataset hold the test data alongside it: keep every test
        # dataset. Pages without one were built from the real input alone.
        if "input" not in data:
            return None, "uses only the real input, and its data holds the input", None
        keep = {k: v for k, v in data.items() if k != "input"}
        if not keep:
            return None, "uses only the real input, and its data holds the input", None
        first = next((k for k in EXAMPLE_KEYS if k in keep), next(iter(keep)))
        public = dict(keep)
        public["input"] = keep[first][0] if first == "examples" else keep[first]
    else:
        return None, "unexpected data", None
    out = page[:i] + json.dumps(public, separators=(",", ":")) + page[end:]
    shim = """<script>window.addEventListener('load',()=>{for(const b of document.querySelectorAll('button')){
if(/^\\s*Your input/.test(b.textContent)){const pressed=b.getAttribute('aria-pressed')==='true';b.style.display='none';
if(pressed){const o=[...b.parentElement.querySelectorAll('button')].find(x=>x!==b);if(o)o.click();}}}
for(const o of document.querySelectorAll('option'))if(/^\\s*Your input/.test(o.textContent))o.remove();});</script>"""
    out = out.replace("</body>", shim + "\n</body>")
    leak = input_leak(out, os.path.join(info["dir"], "input.txt"))
    if leak:
        return None, f"real input would leak ({leak})", None
    return out, None, "examples"


TOKEN = re.compile(r"[A-Za-z]+|\d+|[^\sA-Za-z\d,\"'\[\]{}()]")


def token_runs(text, n=10):
    """Every run of n consecutive tokens holding at least 3 words or numbers (so runs of
    grid punctuation like '. . . .', which any map shares, don't count)."""
    t = TOKEN.findall(text)
    runs = set()
    for i in range(len(t) - n + 1):
        run = tuple(t[i:i + n])
        if sum(x[0].isalnum() for x in run) >= 3:
            runs.add(run)
    return runs


_INPUT_RUNS = {}


def input_leak(page, input_path):
    """Describe any run of the real input found in page, else ''."""
    if not os.path.exists(input_path):
        return ""
    day_dir = os.path.dirname(input_path)
    if input_path not in _INPUT_RUNS:
        runs = token_runs(open(input_path, encoding="utf-8", errors="replace").read())
        for t in glob.glob(os.path.join(day_dir, "test*.txt")):  # shared with an example: not a leak
            runs -= token_runs(open(t, encoding="utf-8", errors="replace").read())
        _INPUT_RUNS[input_path] = runs
    runs = _INPUT_RUNS[input_path]
    found = len(runs & token_runs(page)) if runs else 0
    if found > 3:
        return f"{found} runs of input tokens"
    lines = [l.strip() for l in open(input_path, encoding="utf-8", errors="replace") if l.strip()]
    shared = set()  # lines that are also in the day's test files are test data, not a leak
    for t in glob.glob(os.path.join(os.path.dirname(input_path), "test*.txt")):
        shared |= {l.strip() for l in open(t, encoding="utf-8", errors="replace")}
    long = [l for l in lines if len(l) >= 16 and l not in shared]
    hits = sum(1 for l in set(long) if l in page or json.dumps(l)[1:-1] in page)
    if hits > 2:
        return f"{hits} input lines"
    if len(lines) == 1 and len(lines[0]) >= 40:
        s = lines[0]
        if any(s[k:k + 40] in page for k in range(0, len(s) - 40, max(1, len(s) // 20))):
            return "a run of the input"
    text = "\n".join(lines)
    if len(text) < 300:  # a short input (a key, a number or two) can be written straight into code
        tests = " ".join(open(t, encoding="utf-8", errors="replace").read()
                         for t in glob.glob(os.path.join(day_dir, "test*.txt")))
        words = set()  # the puzzle's own wording ("target area", "position") is not the input
        for t in glob.glob(os.path.join(day_dir, "day[0-9]*.txt")):
            for l in open(t, encoding="utf-8", errors="replace"):
                if "puzzle input" not in l.lower():  # "Your puzzle input is ckczppom." gives the key itself
                    words |= set(re.findall(r"[A-Za-z]+", l))
        keys = {k for k in re.findall(r"\d{4,}|[A-Za-z0-9]{6,}", text)
                if not re.search(r"(?<!\w)" + re.escape(k) + r"(?!\w)", tests)
                and not (k.isalpha() and k in words)}
        found = [k for k in keys if re.search(r"(?<![\w.])" + re.escape(k) + r"(?![\w])", page.replace("_", ""))]
        if found:
            return "the input's " + ", ".join(sorted(found)[:3])
        # short inputs of small numbers (moon positions, say) typed into code in another form:
        # the first numbers of the input, in order, ignoring digits that are part of a name
        num = re.compile(r"(?<![\w.])-?\d+(?![\w.])")
        nums = num.findall(text)
        if len(nums) >= 6:
            run = " " + " ".join(nums[:8]) + " "
            if run in " " + " ".join(num.findall(page)) + " " and run.strip() not in " ".join(num.findall(tests)):
                return "the input's numbers, in order"
    nums = [l for l in lines if re.fullmatch(r"-?\d+", l)]
    if len(nums) >= 20:
        runs = [",".join(nums[k:k + 6]) for k in range(0, len(nums) - 6, max(1, len(nums) // 30))]
        if sum(r in page for r in runs) > 1:
            return "a run of the input's numbers"
    return ""


# ---------------------------------------------------------------- pages

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=Barlow:wght@400;500;600&display=swap" rel="stylesheet">')


def page(title, body, depth, extra_head=""):
    up = "../" * depth
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
{FONTS}
<link rel="stylesheet" href="{up}site.css">
{extra_head}
</head>
<body>
<header class="top"><div class="wrap"><a class="brand" href="{up}index.html">Advent of Code <span>a journey</span></a>
<nav><a href="{up}index.html">Years</a><a href="{up}algorithms.html">Algorithms</a></nav></div></header>
<main class="wrap">
{body}
</main>
<footer class="wrap"><p>Puzzles by <a href="https://adventofcode.com/">Advent of Code</a> (Eric Wastl). Puzzle text and inputs are not reproduced here;
every day links to the original. Visualisations show the puzzles' examples and my own input.</p></footer>
</body>
</html>
"""


def chips(algos, depth):
    up = "../" * depth
    return "".join(f'<a class="chip" href="{up}algorithms.html#{a}">{esc(ALGORITHMS[a][0])}</a>' for a in algos)


def source_block(info, name):
    path = os.path.join(info["dir"], name)
    ext = os.path.splitext(name)[1]
    if ext == ".ipynb":
        nb = json.load(open(path, encoding="utf-8"))
        cells = ["".join(c.get("source", [])) for c in nb.get("cells", []) if c.get("cell_type") == "code"]
        code = "\n\n# ---- next cell ----\n\n".join(c for c in cells if c.strip())
    else:
        code = open(path, encoding="utf-8", errors="replace").read()
    leak = input_leak(code, os.path.join(info["dir"], "input.txt"))
    if leak:
        info.setdefault("withheld", []).append(name)
        return (f'<details class="code"><summary>{esc(name)} <span>{LANG[ext]}</span></summary>'
                f'<p class="mute" style="padding:0 16px 12px">Not shown: this file has the puzzle input written into it.</p></details>')
    return (f'<details class="code" open><summary>{esc(name)} <span>{LANG[ext]}, {code.count(chr(10)) + 1} lines</span></summary>'
            f'<pre><code class="language-{HL[ext]}">{esc(code)}</code></pre></details>')


def day_page(info, prev, nxt, viz_name, viz_note, viz_mode=None):
    y, n = info["year"], info["day"]
    nav = (f'<a href="../day{prev["day"]:02d}/index.html">&larr; Day {prev["day"]}</a>' if prev else "<span></span>") + \
          (f'<a href="../day{nxt["day"]:02d}/index.html">Day {nxt["day"]} &rarr;</a>' if nxt else "<span></span>")
    ans = "".join(f'<div class="card"><p>Part {k + 1}</p><div class="big">{esc(a)}</div></div>' for k, a in enumerate(info["answers"]))
    notes = markdown(info["notes"]) if info["notes"] else '<p class="mute">No write-up yet.</p>'
    puzzle = f'<section class="notes"><h2>The puzzle</h2>{markdown(info["puzzle"])}</section>\n' if info["puzzle"] else ""
    if viz_name:
        runs = ("On the puzzle's example and on my own input." if viz_mode == "full" else "Running on the puzzle's example.")
        viz = (f'<section><h2>Visualisation</h2><p class="mute">{runs} '
               f'<a href="{viz_name}">Open it full size</a>.</p>'
               f'<iframe class="viz" src="{viz_name}" loading="lazy" title="Visualisation"></iframe></section>')
    else:
        viz = f'<section><h2>Visualisation</h2><p class="mute">{esc(viz_note)}</p></section>' if viz_note else ""
    code = "".join(source_block(info, s) for s in info["sources"])
    body = f"""<p class="crumbs"><a href="../../index.html">Years</a> / <a href="../index.html">{y}</a> / Day {n}</p>
<h1><span class="mute">{y} Day {n}:</span> {esc(info['title'])}</h1>
<p><a href="https://adventofcode.com/{y}/day/{n}">The puzzle on adventofcode.com</a> &middot; {', '.join(info['languages']) or 'no code'}</p>
<div class="chips">{chips(info['algorithms'], 2)}</div>
<div class="answers">{ans}</div>
{puzzle}<section class="notes"><h2>Approach</h2>{notes}</section>
{viz}
<section><h2>Solution</h2>{code or '<p class="mute">No code.</p>'}</section>
<nav class="pager">{nav}</nav>"""
    hl = ('<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/styles/github-dark.min.css">'
          '<script src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/highlight.min.js"></script>'
          '<script src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/languages/kotlin.min.js"></script>'
          '<script>addEventListener("DOMContentLoaded",()=>hljs.highlightAll());</script>')
    return page(f"{y} Day {n}: {info['title']}", body, 2, hl)


def year_page(year, days):
    rows = []
    for d in days:
        rows.append(f"""<a class="day" href="day{d['day']:02d}/index.html"><span class="n">{d['day']}</span>
<span class="t">{esc(d['title'])}</span><span class="chips">{''.join(f'<span class="chip">{esc(ALGORITHMS[a][0])}</span>' for a in d['algorithms'][:4])}</span>
<span class="lang">{', '.join(d['languages'])}{' &middot; visualised' if d.get('public_viz') else ''}</span></a>""")
    stars = sum(len(d["answers"]) for d in days)
    body = f"""<p class="crumbs"><a href="../index.html">Years</a> / {year}</p>
<h1>{year}</h1><p><a href="https://adventofcode.com/{year}">Advent of Code {year}</a> &middot; {len(days)} days &middot; {stars} answers &middot;
{', '.join(sorted({l for d in days for l in d['languages']}))}</p>
<div class="days">{''.join(rows)}</div>"""
    return page(f"Advent of Code {year}", body, 1)


def home_page(years):
    cards = []
    for y, days in sorted(years.items(), reverse=True):
        langs = sorted({l for d in days for l in d["languages"]})
        top = {}
        for d in days:
            for a in d["algorithms"]:
                top[a] = top.get(a, 0) + 1
        best = sorted(top, key=lambda a: -top[a])[:5]
        cards.append(f"""<a class="year" href="{y}/index.html"><h2>{y}</h2><p>{len(days)} days &middot; {', '.join(langs)}</p>
<p class="mute">{sum(1 for d in days if d.get('public_viz'))} visualised</p><div class="chips">{''.join(f'<span class="chip">{esc(ALGORITHMS[a][0])}</span>' for a in best)}</div></a>""")
    total = sum(len(d) for d in years.values())
    body = f"""<h1>Advent of Code, {min(years)} to {max(years)}: my solutions</h1>
<p class="lede">My own solutions to every puzzle from {len(years)} years of <a href="https://adventofcode.com/">Advent of Code</a>, {total} days in all, by Gavin Andrews.
They are one way to solve each puzzle, not the only or the best one. For each day: how I approached it,
the algorithms behind it, my code, and an interactive visualisation running on the puzzle's example and on my own input. The first three years were written in Kotlin,
the rest in Python. The <a href="algorithms.html">algorithms page</a> collects every technique across all the years.</p>
<div class="years">{''.join(cards)}</div>"""
    return page("Advent of Code: a journey", body, 0)


def algorithms_page(years):
    uses = {a: [] for a in ALGORITHMS}
    for y, days in years.items():
        for d in days:
            for a in d["algorithms"]:
                uses[a].append(d)
    sections = []
    for cat in CATEGORIES:
        items = []
        for slug, (name, c, desc) in ALGORITHMS.items():
            if c != cat or not uses[slug]:
                continue
            links = "".join(f'<a class="chip" href="{d["year"]}/day{d["day"]:02d}/index.html" title="{esc(d["title"])}">{d["year"]} &middot; {d["day"]}</a>'
                            for d in sorted(uses[slug], key=lambda d: (d["year"], d["day"])))
            items.append(f'<div class="algo" id="{slug}"><h3>{esc(name)} <span class="mute">{len(uses[slug])}</span></h3><p>{esc(desc)}</p><div class="chips">{links}</div></div>')
        if items:
            sections.append(f"<section><h2>{esc(cat)}</h2>{''.join(items)}</section>")
    tagged = sum(1 for days in years.values() for d in days if d["algorithms"])
    body = f"""<h1>Algorithms</h1><p class="lede">Every technique used across the years, with the puzzles that needed it. {tagged} days are tagged so far.</p>
{''.join(sections)}"""
    return page("Advent of Code: algorithms", body, 0)


# ---------------------------------------------------------------- main

def main():
    years = discover()
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    shutil.copy(os.path.join(HERE, "site.css"), os.path.join(OUT, "site.css"))
    open(os.path.join(OUT, ".nojekyll"), "w").close()
    skipped = []
    for y, days in years.items():
        for k, d in enumerate(days):
            out_dir = os.path.join(OUT, str(y), f"day{d['day']:02d}")
            os.makedirs(out_dir)
            viz_name, note = None, None
            if d["viz"]:
                content, why, mode = public_visualisation(d)
                if content:
                    viz_name = os.path.basename(d["viz"])
                    open(os.path.join(out_dir, viz_name), "w", encoding="utf-8", newline="\n").write(content)
                    d["public_viz"] = mode
                    if mode == "examples":
                        skipped.append(f"{y}/{d['day']:02d}: examples only (listed in EXAMPLES_ONLY)")
                else:
                    skipped.append(f"{y}/{d['day']:02d}: {why}")
                    note = "This day's visualisation draws the puzzle input itself, which is not published here."
            html_ = day_page(d, days[k - 1] if k else None, days[k + 1] if k + 1 < len(days) else None, viz_name, note, d.get("public_viz"))
            open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8", newline="\n").write(html_)
        open(os.path.join(OUT, str(y), "index.html"), "w", encoding="utf-8", newline="\n").write(year_page(y, days))
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8", newline="\n").write(home_page(years))
    open(os.path.join(OUT, "algorithms.html"), "w", encoding="utf-8", newline="\n").write(algorithms_page(years))
    n = sum(len(d) for d in years.values())
    print(f"built {n} days in {len(years)} years into {OUT}")
    print(f"{sum(1 for ds in years.values() for d in ds if d.get('public_viz'))} visualisations published "
          f"({sum(1 for ds in years.values() for d in ds if d.get('public_viz') == 'full')} with my input), "
          f"{sum(1 for ds in years.values() for d in ds if d['notes'])} notes, "
          f"{sum(1 for ds in years.values() for d in ds if d['puzzle'])} synopses")
    for s in skipped:
        print("  not published:", s)
    for ds in years.values():
        for d in ds:
            for name in d.get("withheld", []):
                print(f"  code withheld (contains the input): {d['year']}/day{d['day']:02d}/{name}")
    for leftover in glob.glob(os.path.join(OUT, "**", "input*.txt"), recursive=True) + glob.glob(os.path.join(OUT, "**", "day[0-9][0-9].txt"), recursive=True):
        raise SystemExit(f"puzzle file in the site: {leftover}")


if __name__ == "__main__":
    main()
