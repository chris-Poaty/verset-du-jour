#!/usr/bin/env python3
"""Pose le verset, la référence et la signature ARN Ministries sur l'image de fond.

Usage :
    python3 composer.py composition.json

composition.json :
{
  "fond": "fond.png",                 # chemin relatif au JSON ; absent ou introuvable = dégradé de secours
  "sortie": "verset-du-jour.png",     # chemin relatif au JSON
  "modele": "classique",              # classique | impact | citation
  "cote": "gauche",                   # côté du texte : gauche | droite
  "accent": "#E8C27A",                # couleur des mots mis en valeur
  "reference": "Éphésiens 5:15-16",
  "lignes": [                         # une entrée = une ligne affichée
    "Faites donc",
    "{bien attention}",               # {…} = gras blanc
    "[à votre conduite :]",           # […] = gras couleur accent
    "+ Ligne agrandie",               # préfixe "+ " = ligne 1,3× plus grande
    "- ligne réduite"                 # préfixe "- " = ligne 0,75× plus petite
  ],
  "vertical": "centre"                # haut | centre | bas (facultatif)
}

Le rendu passe par Google Chrome en mode headless (1080×1080).
"""
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

CHROME_MAC = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
TAILLE = 1080


def trouver_chrome():
    """Chrome sur le Mac ; Chromium (paquet système ou Playwright) dans l'environnement Linux de Cowork."""
    candidats = [os.environ.get("CHROME"), CHROME_MAC]
    candidats += [shutil.which(n) for n in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser")]
    candidats += sorted(Path.home().glob(".cache/ms-playwright/chromium-*/chrome-linux*/chrome"), reverse=True)
    for c in candidats:
        if c and Path(c).exists():
            return str(c)
    sys.exit("Chrome/Chromium introuvable. Sous Linux : pip install playwright && python3 -m playwright install --with-deps chromium")
SIGNATURE = "ARN MINISTRIES"

NBSP = " "  # espace fine insécable (typographie française)


def typo(texte):
    """Apostrophes courbes et espaces insécables avant : ; ! ? et à l'intérieur des guillemets."""
    texte = texte.replace("'", "’")
    texte = re.sub(r"\s*([:;!?])", lambda m: NBSP + m.group(1), texte)
    texte = re.sub(r"\s*»", " »", texte)
    texte = re.sub(r"«\s*", "« ", texte)
    return texte


def ligne_html(ligne):
    echelle = 1.0
    if ligne.startswith("+ "):
        echelle, ligne = 1.3, ligne[2:]
    elif ligne.startswith("- "):
        echelle, ligne = 0.75, ligne[2:]
    contenu = html.escape(typo(ligne), quote=False)
    contenu = re.sub(r"\[(.+?)\]", r'<span class="accent">\1</span>', contenu)
    contenu = re.sub(r"\{(.+?)\}", r'<span class="fort">\1</span>', contenu)
    return f'<div class="ligne" style="--e:{echelle}">{contenu}</div>'


CSS_COMMUN = """
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1080px; height: 1080px; overflow: hidden; background: #111; }
.toile { position: relative; width: 1080px; height: 1080px; overflow: hidden;
  background: var(--fond) center / cover no-repeat; }
.voile { position: absolute; inset: 0; background: var(--voile); }
.vignette { position: absolute; inset: 0;
  background: radial-gradient(ellipse at center, transparent 55%, rgba(0,0,0,.45) 100%); }
.bloc { position: absolute; top: 0; bottom: 0; width: 600px; display: flex; flex-direction: column;
  justify-content: var(--vertical); padding: 120px 0 150px; }
.gauche .bloc { left: 84px; align-items: flex-start; text-align: left; }
.droite .bloc { right: 84px; align-items: flex-end; text-align: right; }
.texte { font-size: var(--taille); color: #fff; text-shadow: 0 2px 14px rgba(0,0,0,.55); }
.ligne { font-size: calc(1em * var(--e)); white-space: nowrap; }
.accent { color: var(--accent); }
.signature { position: absolute; left: 0; right: 0; bottom: 42px; text-align: center;
  font-family: 'Avenir Next', 'Helvetica Neue', 'Montserrat', 'Liberation Sans', 'DejaVu Sans', sans-serif; font-weight: 400; font-size: 21px;
  letter-spacing: .62em; padding-left: .62em; color: rgba(255,255,255,.72);
  text-shadow: 0 1px 6px rgba(0,0,0,.6); }
"""

CSS_MODELES = {
    # Éphésiens 5:15-16 : casse normale, regular + demi-gras, mots clés dorés, filet + référence en capitales
    "classique": """
.texte { font-family: 'Avenir Next', 'Helvetica Neue', 'Montserrat', 'Liberation Sans', 'DejaVu Sans', sans-serif; font-weight: 400; line-height: 1.18; }
.fort, .accent { font-weight: 600; }
.ref { margin-top: .9em; font-family: 'Avenir Next', 'Montserrat', 'Liberation Sans', 'DejaVu Sans', sans-serif; font-size: 26px; font-weight: 400;
  letter-spacing: .04em; color: rgba(255,255,255,.88); text-transform: uppercase;
  text-shadow: 0 1px 8px rgba(0,0,0,.6); }
.ref::before { content: ''; display: block; width: 120px; height: 2px; background: var(--accent);
  margin-bottom: 26px; }
.droite .ref::before { margin-left: auto; }
""",
    # Jean 7:38 carré : capitales condensées grasses, mots clés en couleur, petit filet + référence espacée
    "impact": """
.texte { font-family: 'Avenir Next Condensed', 'Roboto Condensed', 'Liberation Sans Narrow', 'DejaVu Sans Condensed', sans-serif; font-weight: 700;
  text-transform: uppercase; line-height: 1.04; letter-spacing: .005em; }
.fort { font-weight: 700; }
.ref { margin-top: 1.1em; font-family: 'Avenir Next', 'Montserrat', 'Liberation Sans', 'DejaVu Sans', sans-serif; font-size: 28px; font-weight: 600;
  letter-spacing: .16em; color: var(--accent); text-transform: uppercase; text-align: center;
  align-self: var(--ref-align); text-shadow: 0 1px 8px rgba(0,0,0,.6); }
.ref::before { content: ''; display: block; width: 84px; height: 2px; background: var(--accent);
  margin: 0 auto 26px; }
""",
    # Matthieu 11:28 / Jean 7:38 : citation centrée entre guillemets, première ligne dorée,
    # référence dans un cadre arrondi entre deux filets
    "citation": """
.gauche .bloc, .droite .bloc { align-items: center; text-align: center; }
.texte { font-family: 'Avenir Next', 'Helvetica Neue', 'Montserrat', 'Liberation Sans', 'DejaVu Sans', sans-serif; font-weight: 600; line-height: 1.16;
  letter-spacing: -.01em; }
.fort { font-weight: 700; }
.ref { margin-top: .9em; display: flex; align-items: center; gap: 22px; font-family: 'Avenir Next', 'Montserrat', 'Liberation Sans', 'DejaVu Sans', sans-serif;
  font-size: 30px; font-weight: 600; color: #fff; text-shadow: 0 1px 8px rgba(0,0,0,.6); }
.ref::before, .ref::after { content: ''; width: 90px; height: 2px; background: rgba(255,255,255,.75); }
.ref span { border: 2px solid rgba(255,255,255,.85); border-radius: 40px; padding: 6px 26px 8px; }
""",
}

# Taille de base par modèle (avant ajustement automatique)
TAILLE_BASE = {"classique": 62, "impact": 78, "citation": 60}

AJUSTEMENT_JS = """
<script>
(function () {
  const bloc = document.querySelector('.bloc');
  const texte = document.querySelector('.texte');
  const ref = document.querySelector('.ref');
  const largeurMax = bloc.clientWidth;
  const hauteurMax = bloc.clientHeight - 270 - ref.offsetHeight;
  let taille = parseFloat(getComputedStyle(texte).fontSize);
  for (let i = 0; i < 60; i++) {
    let large = 0;
    texte.querySelectorAll('.ligne').forEach(l => { large = Math.max(large, l.scrollWidth); });
    const k = Math.min(largeurMax / large, hauteurMax / texte.scrollHeight);
    if (Math.abs(k - 1) < 0.01) break;
    taille = Math.max(24, Math.min(taille * k, 112));
    texte.style.fontSize = taille + 'px';
  }
  document.body.dataset.taille = taille.toFixed(1);
})();
</script>
"""


def construire_html(spec, dossier):
    modele = spec.get("modele", "classique")
    if modele not in CSS_MODELES:
        sys.exit(f"Modèle inconnu : {modele} (classique | impact | citation)")
    cote = spec.get("cote", "gauche")
    accent = spec.get("accent", "#E8C27A")
    vertical = {"haut": "flex-start", "centre": "center", "bas": "flex-end"}[spec.get("vertical", "centre")]

    fond = spec.get("fond")
    chemin_fond = (dossier / fond).resolve() if fond else None
    if chemin_fond and chemin_fond.exists():
        fond_css = f"url('{chemin_fond.as_uri()}')"
    else:
        print("Avertissement : fond absent, dégradé de secours utilisé.", file=sys.stderr)
        fond_css = "radial-gradient(circle at 70% 30%, #6b4a22 0%, #2a1c10 45%, #0d0a07 100%)"

    sombre = "rgba(0,0,0,.62)"
    if cote == "gauche":
        voile = f"linear-gradient(90deg, {sombre} 0%, rgba(0,0,0,.35) 45%, rgba(0,0,0,0) 75%)"
    else:
        voile = f"linear-gradient(270deg, {sombre} 0%, rgba(0,0,0,.35) 45%, rgba(0,0,0,0) 75%)"

    lignes = list(spec["lignes"])
    if modele == "citation":
        lignes[0] = re.sub(r"^([+-] )?", lambda m: (m.group(0) or "") + "« ", lignes[0], count=1)
        lignes[-1] = lignes[-1].rstrip() + " »"
    corps = "\n".join(ligne_html(l) for l in lignes)

    reference = html.escape(spec["reference"])
    ref_html = f'<div class="ref"><span>{reference}</span></div>' if modele == "citation" \
        else f'<div class="ref">{reference}</div>'
    ref_align = "center" if modele == "impact" else "auto"

    variables = (f"--fond:{fond_css};--voile:{voile};--accent:{accent};--vertical:{vertical};"
                 f"--taille:{spec.get('taille', TAILLE_BASE[modele])}px;--ref-align:{ref_align}")
    return f"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8">
<style>{CSS_COMMUN}{CSS_MODELES[modele]}</style></head>
<body><div class="toile {cote}" style="{variables}">
<div class="voile"></div><div class="vignette"></div>
<div class="bloc"><div class="texte">{corps}</div>{ref_html}</div>
<div class="signature">{SIGNATURE}</div>
</div>{AJUSTEMENT_JS}</body></html>"""


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    chemin_spec = Path(sys.argv[1]).resolve()
    dossier = chemin_spec.parent
    spec = json.loads(chemin_spec.read_text(encoding="utf-8"))

    page = dossier / "composition.html"
    page.write_text(construire_html(spec, dossier), encoding="utf-8")
    sortie = (dossier / spec.get("sortie", "verset-du-jour.png")).resolve()

    chrome = trouver_chrome()
    profil = tempfile.mkdtemp(prefix="vdj-chrome-")
    try:
        subprocess.run([
            chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
            "--force-device-scale-factor=1", f"--window-size={TAILLE},{TAILLE}",
            "--virtual-time-budget=4000", "--allow-file-access-from-files",
            f"--user-data-dir={profil}", f"--screenshot={sortie}", page.as_uri(),
        ], check=True, capture_output=True, timeout=120)
    finally:
        shutil.rmtree(profil, ignore_errors=True)
    if not sortie.exists():
        sys.exit("Le rendu a échoué : aucune image produite.")
    print(sortie)


if __name__ == "__main__":
    main()
