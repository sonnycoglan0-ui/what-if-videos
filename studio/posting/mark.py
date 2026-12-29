"""usage: python3 posting/mark.py 61 62   -> marks those posts 'scheduled' after Metricool accepted them"""
import json, os, sys
Q = os.path.join(os.path.dirname(os.path.abspath(__file__)), "queue.json"); q = json.load(open(Q)); ns = {int(x) for x in sys.argv[1:]}
for o in q:
    if o["n"] in ns: o["status"] = "scheduled"
json.dump(q, open(Q, "w"), indent=1, ensure_ascii=False); print("marked", sorted(ns))
