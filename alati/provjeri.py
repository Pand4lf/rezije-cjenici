"""Provjera ispravnosti cjenici.json prije objave (format aplikacije Režije).

Pokretanje:  python alati/provjeri.py cjenici.json
Izlaz 0 = ispravno; inače ispisuje greške i vraća 1.
"""
import json
import re
import sys
from datetime import datetime

KLJUCEVI = {
    "STRUJA": ["energija_jt", "energija_vt", "energija_nt", "prijenos_jt", "prijenos_vt", "prijenos_nt",
               "distribucija_jt", "distribucija_vt", "distribucija_nt", "opskrba_mj", "mjerno_mjesto_mj",
               "oie", "pdv_posto", "prag_kwh_6mj", "uvecanje_posto"],
    "PLIN": ["ts1_tm1", "ts1_tm2", "ts1_tm3", "ts2_tm1", "ts2_tm2", "ts2_tm3", "ts2_dodatak_stan",
             "subvencija", "pdv_posto"],
    "VODA": ["vodoopskrba", "odvodnja", "prociscavanje", "pdv_posto", "naknada_koristenje",
             "naknada_zastita_procistac", "naknada_zastita_bez_procistaca", "razvoj_zajednicki",
             "razvoj_posebni", "fiksno_vodoopskrba", "fiksno_odvodnja", "fiksno_prociscavanje"],
}
MJESEC = re.compile(r"^\d{4}-(0[1-9]|1[0-2])$")


def main(put):
    sys.stdout.reconfigure(encoding="utf-8")
    greske = []
    with open(put, encoding="utf-8") as f:
        d = json.load(f)
    if d.get("format") != 1:
        greske.append("format mora biti 1")
    try:
        datetime.fromisoformat(d["provjereno"])
    except Exception:
        greske.append("provjereno mora biti ISO datum i vrijeme, npr. 2026-12-25T12:00")
    idovi = set()
    pocetci = set()
    for c in d.get("cjenici", []):
        cid = c.get("id", "?")
        if cid in idovi:
            greske.append(f"{cid}: id se ponavlja")
        idovi.add(cid)
        u = c.get("usluga")
        if u not in KLJUCEVI:
            greske.append(f"{cid}: nepoznata usluga {u}")
            continue
        if not MJESEC.match(c.get("odMjeseca", "")):
            greske.append(f"{cid}: odMjeseca mora biti yyyy-MM")
        if (u, c.get("odMjeseca")) in pocetci:
            greske.append(f"{cid}: već postoji cjenik za {u} od {c.get('odMjeseca')}")
        pocetci.add((u, c.get("odMjeseca")))
        pd = c.get("potvrdjenoDo")
        if pd is not None and not MJESEC.match(pd):
            greske.append(f"{cid}: potvrdjenoDo mora biti yyyy-MM ili null")
        if not c.get("izvori"):
            greske.append(f"{cid}: nedostaju izvori")
        st = c.get("stavke", {})
        for k in KLJUCEVI[u]:
            v = st.get(k)
            if not isinstance(v, (int, float)):
                greske.append(f"{cid}: nedostaje ili nije broj: {k}")
            elif v < 0:
                greske.append(f"{cid}: negativna vrijednost {k}")
        for k in st:
            if k not in KLJUCEVI[u]:
                greske.append(f"{cid}: nepoznat ključ {k}")
    for iz in d.get("nadzor") or []:
        try:
            re.compile(iz["uzorak"])
        except Exception as e:
            greske.append(f"nadzor {iz.get('id')}: neispravan uzorak ({e})")
    if greske:
        print("GREŠKE:")
        for g in greske:
            print(" -", g)
        return 1
    print(f"Ispravno: {len(d.get('cjenici', []))} cjenika, provjereno {d['provjereno']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "cjenici.json"))
