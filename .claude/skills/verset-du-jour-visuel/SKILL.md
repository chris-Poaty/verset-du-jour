---
name: verset-du-jour-visuel
description: Crée l'image carrée du Verset du Jour d'ARN Ministries dans le style maison - fond photo cinématographique généré avec Flora, texte du verset posé par script (Avenir Next, mots clés en couleur, référence, signature « ARN MINISTRIES »). À utiliser après verset-du-jour-contenu, ou pour « fais l'image du verset », « refais le visuel », « change le fond / la mise en page du verset du jour ».
---

# Verset du Jour : le visuel

Le fond est généré par IA **sans aucun texte**, puis le texte est posé par `scripts/composer.py`
(rendu Chrome headless). Les accents français, la police et la signature sont ainsi toujours exacts.

Chemins relatifs à la racine du projet. Dossier du jour : `Publications/AAAA-MM-JJ/`.

## Entrées

`Publications/AAAA-MM-JJ/fiche.json` (créée par `verset-du-jour-contenu`) : `reference`, `texte_image`,
`mots_cles`, `idee_visuelle`, `ambiance`. Si elle manque, lancer d'abord la skill de contenu.

## Étapes

### 1. Décider de la mise en page

Lire `references/charte-visuelle.md`, puis `Publications/historique.csv`.
- **Modèle** : `classique`, `impact` ou `citation`, selon la charte, et différent de la veille.
- **Côté du texte** : `gauche` ou `droite`, en alternance avec la veille de préférence.
- **Accent** : la couleur liée à l'`ambiance`.

### 2. Générer le fond avec Flora

- Espace : `ws_qd7an5cb406vxaa0ywagn3skt98gxc6d`. Projet : `prj_ns7647dwkd34b5vb6s7b474as58h2sgc`
  (« ARN Ministries – Verset du Jour »).
- Modèle : `t2i-elote-gateway` (Nano Banana 2.1, environ 0,08 $ l'image en 2K), `params` :
  `{"aspect_ratio": "1:1", "resolution": "2K"}`.
- Prompt : le gabarit de `references/charte-visuelle.md`, rempli à partir de `idee_visuelle`, du côté choisi et de l'ambiance.
- **Reprise** : si `Publications/AAAA-MM-JJ/flora_run.txt` existe déjà, une image a déjà été payée. Ne pas en
  générer une autre : lire ce `run_id` avec `flora_list_generations` et passer au téléchargement.
- Sinon, appeler `flora_create_generations` (une seule génération) et écrire aussitôt le `run_id` dans
  `Publications/AAAA-MM-JJ/flora_run.txt` (outil Write).
- Lire le résultat avec `flora_list_generations` (`run_ids`). Pour patienter entre deux lectures, faire le travail
  suivant (écrire `composition.json` avec l'outil Write). **Ne jamais utiliser `sleep`** ni aucune pause dans Bash :
  le 29/10/2026, une pause de ce type a figé la tâche du matin.
- Télécharger l'image produite :
  ```bash
  curl -sSL -o "Publications/AAAA-MM-JJ/fond.png" "<url de sortie>"
  ```

### 3. Contrôler le fond

Ouvrir `fond.png` avec Read et vérifier :
- aucun texte, aucune lettre, aucun filigrane ;
- le sujet est du côté opposé au texte, et la zone du texte est calme ;
- pas de visage visible, pas d'artefact grossier (mains, objets déformés).

En cas de problème, **une seule** nouvelle génération avec un prompt corrigé. Si le fond reste mauvais, garder le
meilleur des deux et le signaler.
En cas d'erreur Flora liée au solde (insufficient_credits, BILLING_*) : ne pas réessayer. Composer quand même
sans fond (le script applique un dégradé de secours) et prévenir l'utilisateur.

### 4. Composer l'image

Écrire `Publications/AAAA-MM-JJ/composition.json` :

```json
{
  "fond": "fond.png",
  "sortie": "verset-du-jour.png",
  "modele": "classique",
  "cote": "gauche",
  "accent": "#E8C27A",
  "reference": "Éphésiens 5:15-16",
  "lignes": [
    "Prenez donc garde",
    "de vous conduire",
    "[avec circonspection,]",
    "non comme des insensés,",
    "{mais comme des sages ;}",
    "[rachetez le temps.]"
  ]
}
```

Balisage des lignes : `[…]` en couleur d'accent et en gras, `{…}` en blanc gras, préfixe `+ ` pour agrandir la ligne,
préfixe `- ` pour la réduire. Facultatif : `"vertical": "haut" | "centre" | "bas"`.
Pour le modèle `citation`, les guillemets « » sont ajoutés automatiquement. La taille du texte s'ajuste
toute seule à la zone disponible.

Puis lancer :
```bash
python3 -I .claude/skills/verset-du-jour-visuel/scripts/composer.py "Publications/AAAA-MM-JJ/composition.json"
```

### 5. Vérifier le rendu final

Ouvrir `verset-du-jour.png` avec Read et contrôler :
- le texte est exactement `texte_image`, accents compris, sans ligne coupée ni débordement ;
- il reste lisible sur le fond (sinon : changer de côté, `vertical`, ou régénérer le fond) ;
- la référence et la signature ARN MINISTRIES sont présentes.

Corriger `composition.json` puis relancer le script autant de fois que nécessaire : cette étape est gratuite.

### 6. Mettre à jour l'historique

Compléter, dans `Publications/historique.csv`, la ligne du jour avec `modele;cote;accent`.

## Sortie attendue

Dans le dossier du jour : `fond.png`, `composition.json`, `composition.html` et **`verset-du-jour.png`**, l'image à
publier. Montrer l'image finale à l'utilisateur.
