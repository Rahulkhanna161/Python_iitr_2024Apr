"""Count consecutive duplicate lines read from stdin (like `uniq -c`).

Usage: sort input.txt | python count_sorted.py
"""
import sys

prev = None
count = 0
for line in sys.stdin:
    line = line.rstrip("\n")
    if line == prev:
        count += 1
    else:
        if prev is not None:
            print(prev, count)
        count = 1
        prev = line

if prev is not None:
    print(prev, count)
