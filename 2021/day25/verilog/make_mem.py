"""Turn a sea-cucumber map into e.mem / s.mem for $readmemb, plus params.vh.

Each .mem line is one row as W binary digits, most significant bit first, so
column c (bit c) is the c-th character from the right.

    python make_mem.py ../input.txt      (or ../test.txt)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def bits(row, ch):
    return "".join("1" if c == ch else "0" for c in reversed(row))


def main(path):
    rows = [line.strip() for line in open(path) if line.strip()]
    for name, ch in (("e.mem", ">"), ("s.mem", "v")):
        with open(os.path.join(HERE, name), "w") as f:
            f.write("\n".join(bits(r, ch) for r in rows) + "\n")
    with open(os.path.join(HERE, "params.vh"), "w") as f:
        f.write(f"localparam W = {len(rows[0])};\nlocalparam H = {len(rows)};\n")
    print(f"{len(rows[0])} x {len(rows)} grid from {path}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "input.txt"))
