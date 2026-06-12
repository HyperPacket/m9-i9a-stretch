import sys
import os
sys.path.insert(0, os.path.abspath("."))
import queries
import rdflib
g = rdflib.Graph()
g.parse("data/publications.ttl", format="turtle")

for q in [queries.q1, queries.q2, queries.q3, queries.q4, queries.q5, queries.q6, queries.q7, queries.q8]:
    print("-----", q.__name__)
    res = g.query(q())
    if res.type == "ASK":
        print(bool(res))
    elif res.type == "CONSTRUCT":
        print(len(res))
    else:
        for i, row in enumerate(res):
            if i >= 5: break
            print(row)
