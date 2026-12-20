"""Build internet-protocol-version-7.html: every address sorted into TLS and SSL, and each one's ABBAs, ABAs and BABs inside and outside the
brackets.

Run from anywhere:  python build.py
"""
import contextlib
import io
import json
import os
import runpy
import shutil
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)
SCRIPT = os.path.join(DAY_DIR, "day07.py")


def solve(input_path):
    """Run day07.py on input_path (it reads input.txt from the current directory).
    Returns its global names and its printed answers."""
    old = os.getcwd()
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(input_path, os.path.join(tmp, "input.txt"))
        os.chdir(tmp)
        try:
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                ns = runpy.run_path(SCRIPT)
        finally:
            os.chdir(old)
    lines = out.getvalue().splitlines()
    printed = dict(line.split(": ", 1) for line in lines if line.startswith("Part") and ": " in line)
    printed["lines"] = lines
    return ns, printed


def write(data):
    with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
        html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
    out = os.path.join(HERE, "internet-protocol-version-7.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# The solution is Kotlin (Day7.kt), and there is no Kotlin compiler here, so this build repeats it in
# Python: an address alternates between supernet text and [hypernet] text. It supports TLS (part 1)
# if some supernet part holds an ABBA (xyyx, x != y) and no hypernet part does; it supports SSL
# (part 2) if a supernet ABA (xyx) has its BAB (yxy) in some hypernet part. For the page it records
# where each match is, as [start, length, kind] marks on the address.
import re


def parts(addr):
    out, i = [], 0
    for m in re.finditer(r"\[([a-z]*)\]", addr):
        out.append((i, addr[i:m.start()], False))
        out.append((m.start() + 1, m.group(1), True))
        i = m.end()
    out.append((i, addr[i:], False))
    return out


def check(addr):
    marks, abba_in, abba_hyper, abas, babs = [], False, False, [], []
    for off, s, hyper in parts(addr):
        for i in range(len(s) - 3):
            if s[i] == s[i + 3] and s[i + 1] == s[i + 2] and s[i] != s[i + 1]:
                marks.append([off + i, 4, "hyper-abba" if hyper else "abba"])
                abba_hyper |= hyper
                abba_in |= not hyper
        for i in range(len(s) - 2):
            if s[i] == s[i + 2] and s[i] != s[i + 1]:
                (babs if hyper else abas).append((off + i, s[i:i + 3]))
    tls = abba_in and not abba_hyper
    ssl = None
    for p, a in abas:
        q = next((q for q, b in babs if b == a[1] + a[0] + a[1]), None)
        if q is not None:
            ssl = [p, q]
            marks += [[p, 3, "aba"], [q, 3, "bab"]]
            break
    return {"addr": addr, "tls": tls, "ssl": ssl is not None, "marks": marks}


def dataset(name, label):
    rows = [check(l.strip()) for l in open(os.path.join(DAY_DIR, name)) if l.strip()]
    return {"label": label, "rows": rows, "answers": [sum(r["tls"] for r in rows), sum(r["ssl"] for r in rows)]}


data = {"example": dataset("test.txt", "Example: TLS"), "example2": dataset("test2.txt", "Example: SSL"),
        "input": dataset("input.txt", "Your input")}
assert [r["tls"] for r in data["example"]["rows"]] == [True, False, False, True]
assert [r["ssl"] for r in data["example2"]["rows"]] == [True, False, True, True]
assert data["input"]["answers"] == [105, 258]
write(data)
