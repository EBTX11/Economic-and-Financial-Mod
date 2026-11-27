"""Lit les lignes EF_RELEVE de un ou deux debug.log (les lignes EF_RELEVE y sont ecrites) et resume par annee.
   py releve.py game_A.log [game_B.log]"""
import sys, re, statistics, collections
def lire(p):
    d = collections.defaultdict(dict)
    for l in open(p, encoding="utf-8", errors="replace"):
        i = l.find("EF_RELEVE;")
        if i < 0: continue
        c = l[i:].strip().split(";")
        if len(c) < 8: continue
        an = re.search(r"\d{4}", c[1]).group(0)
        try: d[an][c[2]] = [float(x.replace(",", "").replace(" ", "")) for x in c[3:8]]
        except ValueError: pass
    return d
cols = ["PIB", "masse", "valeur", "inflation", "or"]
runs = [lire(p) for p in sys.argv[1:]]
for an in sorted(set().union(*runs)):
    ligne = [an]
    for r in runs:
        v = r.get(an, {})
        ligne.append(f"{len(v):3} pays | " + " | ".join(f"{k} med {statistics.median([x[i] for x in v.values()]):.3g}" for i, k in enumerate(cols)) if v else "-")
    print("   ||   ".join(ligne))
