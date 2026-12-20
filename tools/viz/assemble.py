"""assemble.py DAYDIR SRC.html : inline kit.css/kit.js into SRC, write DAYDIR/visualisation/template.html,
run build.py, then screenshot the built page (all hashes given after --shots).

Screenshots and the headless Chrome profile go to $VIZ_SHOTS (default: a viz-shots folder in the
system temp directory), never into the repo."""
import os, subprocess, sys, glob, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
SHOTS = os.environ.get("VIZ_SHOTS", os.path.join(tempfile.gettempdir(), "viz-shots"))
os.makedirs(SHOTS, exist_ok=True)
day, src = sys.argv[1], sys.argv[2]
H = int(sys.argv[sys.argv.index("--h") + 1]) if "--h" in sys.argv else 1100
if "--h" in sys.argv:
    i = sys.argv.index("--h"); del sys.argv[i:i + 2]
shots = sys.argv[sys.argv.index("--shots") + 1:] if "--shots" in sys.argv else [""]
viz = os.path.join(day, "visualisation")
os.makedirs(viz, exist_ok=True)
html = open(src, encoding="utf-8").read()
head = """<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=Barlow:wght@400;500;600&display=swap" rel="stylesheet">
<style>
""" + open(os.path.join(HERE, "kit.css"), encoding="utf-8").read()
html = html.replace("<!--HEAD-->", head).replace("<!--/HEAD-->", "</style>")
html = html.replace("//KIT", open(os.path.join(HERE, "kit.js"), encoding="utf-8").read())
open(os.path.join(viz, "template.html"), "w", encoding="utf-8", newline="\n").write(html)
r = subprocess.run([sys.executable, "build.py"], cwd=viz, capture_output=True, text=True)
print(r.stdout[-3000:], r.stderr[-3000:])
if r.returncode:
    sys.exit(1)
out = [f for f in glob.glob(os.path.join(viz, "*.html")) if not f.endswith("template.html")]
out = max(out, key=os.path.getmtime)
chrome = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
tag = os.path.basename(os.path.dirname(os.path.abspath(day))) + os.path.basename(os.path.abspath(day))
for h in shots:
    png = os.path.join(SHOTS, f"{tag}{'-' + h if h else ''}.png")
    url = "file:///" + os.path.abspath(out).replace("\\", "/") + (f"#{h}" if h else "")
    r = subprocess.run([chrome, "--headless=new", f"--user-data-dir={SHOTS}/prof", f"--window-size=1400,{H}",
                        "--virtual-time-budget=5000", "--enable-logging=stderr", "--v=0", f"--screenshot={png}", url],
                       capture_output=True, text=True, timeout=120)
    errs = [l for l in r.stderr.splitlines() if "CONSOLE" in l]
    print("shot", png, *errs[:8], sep="\n  ")
