#!/bin/sh
# Simulate the sea-cucumber circuit in Questa: ./run.sh [../test.txt | ../input.txt]
# Prints "Part 1: N" (58 for the example, 492 for my input).
set -e
cd "$(dirname "$0")"
Q=${QUESTA:-/c/altera/25.1std/questa_fse/win64}
python make_mem.py "${1:-../input.txt}"
[ -d work ] || "$Q/vlib" work
"$Q/vlog" -quiet +incdir+. cucumbers.v tb.v
"$Q/vsim" -c -onfinish exit -do "run -all; quit -f" tb | grep "Part 1"
