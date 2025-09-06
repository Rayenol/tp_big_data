#!/usr/bin/env python3
import sys
from collections import defaultdict

store_sales = defaultdict(float)

for line in sys.stdin:
    store, cost = line.strip().split("\t")
    store_sales[store] += float(cost)

for store, total_sales in store_sales.items():
    print("{}\t{}".format(store, total_sales))

