"""mkbuild.py DAYDIR OUTNAME "doc line" < body  -> DAYDIR/visualisation/build.py"""
import os, sys, textwrap
HERE = os.path.dirname(os.path.abspath(__file__))
day, outname, doc = sys.argv[1:4]
script = os.path.basename(os.path.abspath(day)) + ".py"
head = open(os.path.join(HERE, "build_head.py"), encoding="utf-8").read()
doc = "\n".join(textwrap.wrap(doc, 100, subsequent_indent=""))
head = head.replace("DOC", doc).replace("OUTNAME", outname).replace("SCRIPTNAME", script)
os.makedirs(os.path.join(day, "visualisation"), exist_ok=True)
open(os.path.join(day, "visualisation", "build.py"), "w", encoding="utf-8", newline="\n").write(head + sys.stdin.read())
