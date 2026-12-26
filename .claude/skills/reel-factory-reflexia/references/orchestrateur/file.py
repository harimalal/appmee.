#!/usr/bin/env python3
"""File et registre des reels. Usage : file.py etat | verifier N N N | statut N <statut>"""
import json, sys, os
D = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(D, "registre.json")
d = json.load(open(P)); R = d["reels"]; get = lambda n: next(r for r in R if str(r["n"]) == str(n))
def etat():
    for r in R: print(f'{r["n"]:>3} {r["statut"]:<10} {r["gisement"]:<11} {r["format"]:<24} {r["style"]:<28} {r["sujet"]}')
def verifier(ns):
    lot = [get(n) for n in ns]; err = []
    for k in ("gisement", "format", "style", "structure", "son"):
        v = [r[k] for r in lot]
        if len(set(v)) < len(v): err.append(f"{k} en double dans le lot : {v}")
    avant = [r for r in R if r not in lot][-6:]
    for r in lot:
        for a in avant:
            if r["style"] == a["style"]: err.append(f'N°{r["n"]} : style « {r["style"]} » déjà pris par le N°{a["n"]}')
        for k in ("preuve", "mot_cle", "ressource"):
            if not r.get(k): err.append(f'N°{r["n"]} : {k} manquant')
    print("\n".join(err) or "LOT VALIDE"); sys.exit(bool(err))
c = sys.argv[1] if len(sys.argv) > 1 else "etat"
if c == "etat": etat()
elif c == "verifier": verifier(sys.argv[2:])
elif c == "statut": get(sys.argv[2])["statut"] = sys.argv[3]; json.dump(d, open(P, "w"), ensure_ascii=False, indent=1)
