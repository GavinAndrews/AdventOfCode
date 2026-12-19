"""Build packets.html: run ../day16.py on every example from the puzzle and on the real input,
and inject into template.html each transmission's bits, every field the parser reads (where it
starts, how long it is, what it means, which packet it belongs to), and the packet tree with
each packet's value.

The fields come from a traced copy of day16.py's parse(); the build checks that the traced tree
is exactly the tree day16.py builds, and that the values and version sums match its answers.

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
SCRIPT = os.path.join(DAY_DIR, "day16.py")

# The examples in day16.txt: (hex, what the puzzle says about it).
EXAMPLES = [
    ("D2FE28", "a literal: 2021"),
    ("38006F45291200", "operator, length type 0: literals 10 and 20"),
    ("EE00D40C823060", "operator, length type 1: literals 1, 2 and 3"),
    ("8A004A801A8002F478", "version sum 16"),
    ("620080001611562C8802118E34", "version sum 12"),
    ("C0015000016115A2E0802F182340", "version sum 23"),
    ("A0016C880162017C3686B18A3D4780", "version sum 31"),
    ("C200B40A82", "sum of 1 and 2 = 3"),
    ("04005AC33890", "product of 6 and 9 = 54"),
    ("880086C3E88112", "minimum of 7, 8, 9 = 7"),
    ("CE00C43D881120", "maximum of 7, 8, 9 = 9"),
    ("D8005AC2A8F0", "5 < 15, so 1"),
    ("F600BC2D8F", "5 > 15 is false, so 0"),
    ("9C005AC2F8F0", "5 = 15 is false, so 0"),
    ("9C0141080250320F1802104A08", "1 + 3 = 2 * 2, so 1"),
]


def solve(text):
    """Run day16.py on a transmission (it reads input.txt from the current directory)."""
    old = os.getcwd()
    with tempfile.TemporaryDirectory() as tmp:
        with open(os.path.join(tmp, "input.txt"), "w") as f:
            f.write(text + "\n")
        os.chdir(tmp)
        try:
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                ns = runpy.run_path(SCRIPT)
        finally:
            os.chdir(old)
    printed = dict(line.split(": ") for line in out.getvalue().splitlines())
    return ns, [int(printed["Part 1"]), int(printed["Part 2"])]


def traced(bits):
    """day16.py's parse(), also recording every field read. Returns (tree, fields, packets)."""
    fields, packets = [], []

    def field(i, n, kind, pid, value):
        fields.append([i, n, kind, pid, value])
        return value

    def parse(i, parent):
        pid = len(packets)
        me = {"parent": parent, "start": i, "children": []}
        packets.append(me)
        version = field(i, 3, "V", pid, int(bits[i:i + 3], 2))
        type_id = field(i + 3, 3, "T", pid, int(bits[i + 3:i + 6], 2))
        me.update(version=version, type=type_id)
        i += 6
        if type_id == 4:
            value, more = 0, True
            while more:
                more = field(i, 1, "G", pid, int(bits[i])) == 1
                value = value << 4 | field(i + 1, 4, "D", pid, int(bits[i + 1:i + 5], 2))
                i += 5
            me.update(value=value, end=i)
            return {"version": version, "type": type_id, "value": value}, i
        children = []
        if field(i, 1, "I", pid, int(bits[i])) == 0:
            length = field(i + 1, 15, "L", pid, int(bits[i + 1:i + 16], 2))
            i += 16
            end = i + length
            while i < end:
                me["children"].append(len(packets))
                child, i = parse(i, pid)
                children.append(child)
        else:
            count = field(i + 1, 11, "N", pid, int(bits[i + 1:i + 12], 2))
            i += 12
            for _ in range(count):
                me["children"].append(len(packets))
                child, i = parse(i, pid)
                children.append(child)
        me["end"] = i
        return {"version": version, "type": type_id, "children": children}, i

    tree, end = parse(0, -1)
    if end < len(bits):
        fields.append([end, len(bits) - end, "P", -1, 0])  # padding
    return tree, fields, packets


def dataset(name, text, note):
    ns, answers = solve(text)
    bits = ns["to_bits"](text)
    tree, fields, packets = traced(bits)
    assert tree == ns["packet"], "traced parse differs from day16.py"
    assert sum(f[1] for f in fields) == len(bits)

    def walk(t, pid):  # evaluate with day16.py's own evaluate(), packet by packet
        packets[pid]["valueOut"] = str(ns["evaluate"](t))
        for c, cid in zip(t.get("children", []), packets[pid]["children"]):
            walk(c, cid)

    walk(tree, 0)
    assert packets[0]["valueOut"] == str(answers[1])
    assert sum(p["version"] for p in packets) == answers[0]
    for p in packets:
        if "value" in p:
            p["value"] = str(p["value"])
    return {"name": name, "note": note, "hex": text, "bits": bits, "fields": fields, "packets": packets,
            "answers": [str(a) for a in answers]}


data = [dataset(h, h, note) for h, note in EXAMPLES]
with open(os.path.join(DAY_DIR, "input.txt")) as f:
    data.append(dataset("input", f.read().strip(), "your input"))
for d in data:
    print(f"{d['name'][:30]:30} {len(d['bits']):5} bits, {len(d['packets']):3} packets, "
          f"version sum {d['answers'][0]}, value {d['answers'][1]}")

with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
    html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "packets.html")
with open(out, "w", encoding="utf-8", newline="\n") as f:
    f.write(html)
print("wrote", out, f"({os.path.getsize(out):,} bytes)")
