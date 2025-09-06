#!/usr/bin/env python3
import sys

for line in sys.stdin:
    fields = line.strip().split()
    if len(fields) == 6:
        store = fields[2]
        cost = float(fields[4])
        print("{}\t{}".format(store, cost))
