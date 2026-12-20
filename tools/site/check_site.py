"""Load every public visualisation in docs/ in headless Chrome and report console errors.

    python tools/site/check_site.py [YYYY/dayNN ...]

Screenshots go to $VIZ_SHOTS/site (default: the system temp directory), never into the repo.
"""
import glob
import os
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
SHOTS = os.path.join(os.environ.get("VIZ_SHOTS", os.path.join(tempfile.gettempdir(), "viz-shots")), "site")
os.makedirs(SHOTS, exist_ok=True)

pages = [p for p in glob.glob(os.path.join(ROOT, "docs", "*", "day*", "*.html")) if not p.endswith("index.html")]
if len(sys.argv) > 1:
    pages = [p for p in pages if any(a.replace("/", os.sep) in p for a in sys.argv[1:])]
bad = 0
for p in sorted(pages):
    tag = "-".join(p.split(os.sep)[-3:-1])
    png = os.path.join(SHOTS, tag + ".png")
    r = subprocess.run([CHROME, "--headless=new", f"--user-data-dir={SHOTS}/prof", "--window-size=1400,1100",
                        "--virtual-time-budget=5000", "--enable-logging=stderr", "--v=0", f"--screenshot={png}",
                        "file:///" + p.replace("\\", "/")], capture_output=True, text=True, timeout=120)
    errs = [l.split("CONSOLE", 1)[1] for l in r.stderr.splitlines() if "CONSOLE" in l]
    if errs:
        bad += 1
        print(tag, *errs[:4], sep="\n   ")
print(f"{len(pages)} pages checked, {bad} with console output; screenshots in {SHOTS}")
