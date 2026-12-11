---
name: verset-du-jour-contenu
description: Choisit le verset du jour d'ARN Ministries (thèmes foi, espoir, encouragement, délivrance, victoire, bénédiction), récupère le texte exact de la Louis Segond 1910 et rédige la méditation dans le style maison (4 paragraphes, déclaration finale « au nom de Jésus-Christ »). À utiliser pour « verset du jour », « prépare le verset de demain », « écris la méditation sur tel verset », ou comme première étape de la publication quotidienne, avant la skill verset-du-jour-visuel.
---

# Verset du Jour : choix et rédaction

Produit, pour une date donnée, le texte prêt à publier sur WhatsApp et une fiche pour la skill visuelle.

Tous les chemins sont relatifs à la racine du projet (`ARN Ministries/1)-Verset du Jour/`).

## Entrées

- **Date** : aujourd'hui par défaut (ou la date demandée par l'utilisateur).
- **Verset ou thème imposé** (facultatif) : si l'utilisateur en donne un, l'utiliser et sauter l'étape 2.
- **Lien** (facultatif) : ajouté en fin de texte avec 📍.

## Étapes

### 1. Préparer le dossier du jour

Créer `Publications/AAAA-MM-JJ/`. Si `texte.txt` y existe déjà, ne pas l'écraser sans accord : signaler et s'arrêter.

### 2. Choisir le thème

Rotation par jour de la semaine :

| Lundi | Mardi | Mercredi | Jeudi | Vendredi | Samedi | Dimanche |
|---|---|---|---|---|---|---|
| Foi | Espoir | Encouragement | Délivrance | Victoire | Bénédiction | le thème le moins publié sur les 14 derniers jours |

### 3. Choisir le verset

1. Lire `Publications/historique.csv` (`date;theme;reference;modele;cote;accent`).
2. Puiser dans `references/banque-versets.md` (section du thème), ou choisir hors banque un verset qui sert clairement le thème.
3. Règles :
   - jamais une référence déjà présente dans l'historique sur les 365 derniers jours ;
   - pas le même livre biblique que les 3 dernières publications ;
   - alterner Ancien et Nouveau Testament quand c'est possible ;
   - un verset court et frappant (idéalement ≤ 35 mots, 45 au maximum) : il doit tenir sur l'image ;
   - un verset dont le sens propre, dans son contexte, porte réellement le thème.

### 4. Récupérer le texte exact (Louis Segond 1910)

```bash
python3 -I .claude/skills/verset-du-jour-contenu/scripts/lsg.py "Ésaïe 41:10"
```

Ne **jamais** écrire le verset de mémoire. Ajustements permis, et seulement ceux-là :
- ponctuation finale `;` ou `,` remplacée par `.` ;
- dans les Psaumes et Proverbes, la majuscule de début de vers en milieu de phrase passe en minuscule (« …entend, Et il les délivre » → « …entend, et il les délivre ») ;
- extrait d'un passage long : couper à une fin de proposition, sans changer un mot.

Si le texte renvoyé ne correspond pas à l'idée attendue (décalage de numérotation des Psaumes), essayer le verset voisin et corriger la référence.

### 5. Rédiger la méditation

Lire `references/charte-editoriale.md` en entier avant d'écrire : structure en 4 paragraphes, ton, garde-fous, exemples.
Lire aussi les `texte.txt` des 7 derniers jours dans `Publications/` pour ne pas répéter les mêmes ouvertures ni les mêmes formules.

Relire ensuite le texte avec ces vérifications :
- 90 à 150 mots, 4 paragraphes, vouvoiement, fin « au nom de Jésus-Christ. » ;
- fidèle au contexte du verset ;
- typographie française (’ « » espace avant : ; ! ?) ;
- aucune faute d'orthographe ni d'accord.

### 6. Écrire les fichiers

**`Publications/AAAA-MM-JJ/texte.txt`**, gabarit exact :

```
📖 𝓥𝓮𝓻𝓼𝓮𝓽 𝓭𝓾 𝓙𝓸𝓾𝓻

RÉFÉRENCE EN MAJUSCULES

*Texte du verset.*

==================================

Paragraphe 1

Paragraphe 2

Paragraphe 3

Paragraphe 4
```

(+ ligne vide et `📍 <lien>` si un lien a été fourni.)

**`Publications/AAAA-MM-JJ/fiche.json`**, lu par la skill visuelle :

```json
{
  "date": "2026-10-28",
  "theme": "Espoir",
  "reference": "Lamentations 3:22-23",
  "texte": "Les bontés de l’Éternel ne sont pas épuisées, ses compassions ne sont pas à leur terme ; elles se renouvellent chaque matin. Oh ! que ta fidélité est grande !",
  "texte_image": "texte à afficher sur l'image : le verset entier, ou un extrait exact s'il dépasse ~35 mots",
  "mots_cles": ["se renouvellent chaque matin", "ta fidélité"],
  "idee_visuelle": "lever de soleil doré sur une prairie couverte de rosée, toile d'araignée perlée au premier plan",
  "ambiance": "doree"
}
```

- `mots_cles` : 1 à 3 groupes de mots **présents mot pour mot** dans `texte_image`, ceux qui portent la promesse.
- `idee_visuelle` : une scène symbolique concrète, photographiable, sans visage visible (silhouette de dos admise), sans représentation de Jésus.
- `ambiance` : `doree` (coucher/lever de soleil, tons ambre), `verte` (nature fraîche, eau, mousse), `bleue` (aube, ciel, mer), `nocturne` (étoiles, bougie, lampe).

### 7. Mettre à jour l'historique

Ajouter une ligne à `Publications/historique.csv` : `AAAA-MM-JJ;Thème;Référence;;;` (les trois dernières colonnes sont remplies par la skill visuelle).

## Sortie attendue

Afficher à l'utilisateur la référence, le thème et le texte complet de `texte.txt`. Enchaîner ensuite avec la skill `verset-du-jour-visuel` si la publication complète est demandée.
