#!/usr/bin/env python3
"""Récupère le texte exact d'un passage dans la Louis Segond 1910 (api.getbible.net).

Usage :
    python3 lsg.py "Jean 7:38"
    python3 lsg.py "Éphésiens 5:15-16"
    python3 lsg.py "1 Corinthiens 15:57"

Sortie : JSON {"reference", "reference_maj", "texte", "versets": [...]}
"""
import json
import re
import sys
import unicodedata
import urllib.request

LIVRES = [
    "Genèse", "Exode", "Lévitique", "Nombres", "Deutéronome", "Josué", "Juges", "Ruth",
    "1 Samuel", "2 Samuel", "1 Rois", "2 Rois", "1 Chroniques", "2 Chroniques", "Esdras",
    "Néhémie", "Esther", "Job", "Psaumes", "Proverbes", "Ecclésiaste", "Cantique des cantiques",
    "Ésaïe", "Jérémie", "Lamentations", "Ézéchiel", "Daniel", "Osée", "Joël", "Amos", "Abdias",
    "Jonas", "Michée", "Nahum", "Habacuc", "Sophonie", "Aggée", "Zacharie", "Malachie",
    "Matthieu", "Marc", "Luc", "Jean", "Actes", "Romains", "1 Corinthiens", "2 Corinthiens",
    "Galates", "Éphésiens", "Philippiens", "Colossiens", "1 Thessaloniciens",
    "2 Thessaloniciens", "1 Timothée", "2 Timothée", "Tite", "Philémon", "Hébreux", "Jacques",
    "1 Pierre", "2 Pierre", "1 Jean", "2 Jean", "3 Jean", "Jude", "Apocalypse",
]
ALIAS = {"psaume": 19, "ps": 19, "cantique": 22, "esaie": 23, "isaie": 23, "ezechiel": 26,
         "actesdesapotres": 44, "ecclesiastes": 21, "qohelet": 21}


def cle(nom):
    nom = unicodedata.normalize("NFD", nom)
    nom = "".join(c for c in nom if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]", "", nom.lower())


INDEX = {cle(n): i + 1 for i, n in enumerate(LIVRES)}
INDEX.update(ALIAS)


def analyser(ref):
    m = re.match(r"^\s*(.+?)\s+(\d+)\s*[:.,]\s*(\d+)(?:\s*[-–]\s*(\d+))?\s*$", ref)
    if not m:
        sys.exit(f"Référence illisible : {ref!r} (format attendu : 'Livre 3:16' ou 'Livre 3:16-18')")
    livre, chap, debut, fin = m.group(1), int(m.group(2)), int(m.group(3)), m.group(4)
    num = INDEX.get(cle(livre))
    if not num:
        sys.exit(f"Livre inconnu : {livre!r}")
    return num, chap, debut, int(fin) if fin else debut


def recuperer(ref):
    num, chap, debut, fin = analyser(ref)
    url = f"https://api.getbible.net/v2/ls1910/{num}/{chap}.json"
    req = urllib.request.Request(url, headers={"User-Agent": "verset-du-jour/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    versets = [v for v in data["verses"] if debut <= v["verse"] <= fin]
    if len(versets) != fin - debut + 1:
        sys.exit(f"Versets introuvables pour {ref} (chapitre de {len(data['verses'])} versets)")
    textes = [re.sub(r"\s+", " ", v["text"].replace(" ", " ")).strip() for v in versets]
    livre = LIVRES[num - 1]
    plage = f"{debut}" if debut == fin else f"{debut}-{fin}"
    reference = f"{livre} {chap}:{plage}"
    return {
        "reference": reference,
        "reference_maj": reference.upper(),
        "texte": " ".join(textes),
        "versets": [{"verset": v["verse"], "texte": t} for v, t in zip(versets, textes)],
    }


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    print(json.dumps(recuperer(" ".join(sys.argv[1:])), ensure_ascii=False, indent=2))
