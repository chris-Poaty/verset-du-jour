# Charte visuelle – Verset du Jour (ARN Ministries)

Analyse des visuels publiés (dossier `Exemples/`).

## Constantes

- **Format** : carré 1080 × 1080.
- **Fond** : photographie réaliste, cinématographique, générée par IA. Faible profondeur de champ (bokeh), lumière naturelle dramatique (heure dorée, contre-jour, rayons), couleurs riches.
- **Symbolisme** : le fond illustre une image concrète du verset (eau vive → eau qui coule ; temps → sablier et montre ; fardeau → homme chargé, vu de dos).
- **Composition** : sujet sur un tiers de l'image, texte dans l'espace calme opposé. Jamais de texte sur le sujet.
- **Texte** : blanc, légère ombre portée, 2 ou 3 groupes de mots clés dans une couleur d'accent tirée de la photo.
- **Référence** : sous le texte, avec un filet fin.
- **Signature** : `A R N   M I N I S T R I E S`, petites capitales très espacées, blanc à ~70 %, centrée en bas. Toujours présente.
- Aucun logo, aucun autre texte, aucune date.

## Les 3 modèles de mise en page

| Modèle | Inspiré de | Police | Casse | Alignement | Référence |
|---|---|---|---|---|---|
| `classique` | Éphésiens 5:15-16 | Avenir Next regular + demi-gras | normale | vers le bord (gauche ou droite) | filet doré 120 px au-dessus, CAPITALES fines |
| `impact` | Jean 7:38 (carré) | Avenir Next Condensed gras | MAJUSCULES | vers le bord | petit filet + référence espacée couleur accent, centrée |
| `citation` | Matthieu 11:28 / Jean 7:38 | Avenir Next demi-gras | normale, entre « » | centré dans sa moitié | cadre arrondi entre deux filets |

Choix du modèle :
- verset court et percutant (≤ 20 mots, promesse forte) → `impact` ;
- parole directe de Jésus ou de Dieu (« Venez à moi », « Ne crains rien ») → `citation` ;
- exhortation, sagesse, verset plus long → `classique` ;
- ne pas utiliser le même modèle 2 jours de suite (voir `Publications/historique.csv`).

## Couleurs d'accent par ambiance

| Ambiance | Accent | Usage |
|---|---|---|
| `doree` | `#E8C27A` (or chaud) | couchers/levers de soleil, sable, bois, automne |
| `verte` | `#9BD77A` (vert tendre) ou `#5BC0E8` si de l'eau domine | nature fraîche, mousse, forêt |
| `bleue` | `#5BC0E8` (bleu ciel) | eau, ciel, aube froide, mer |
| `nocturne` | `#F2D492` (or pâle) | nuit, étoiles, bougie, lampe |

## Découpage des lignes

Le découpage fait le style : à faire à la main, jamais en paragraphe continu.
- 4 à 8 lignes, 2 à 5 mots par ligne, coupures aux articulations naturelles (après une virgule, avant une proposition).
- Les mots clés de `fiche.json` → `[…]` (couleur accent, gras). 1 à 3 groupes maximum.
- Modèle `classique` : on peut mettre une proposition importante en `{…}` (blanc gras), comme « comme des sages, ».
- Modèle `citation` : la première ligne (l'appel) en `+ […]` pour l'agrandir en or.
- Modèle `impact` : une fin de verset secondaire (« comme dit l'Écriture. ») en `- ` pour la réduire.
- Le texte de l'image doit être **mot pour mot** `texte_image` de la fiche : aucune paraphrase.

## Gabarit de prompt pour le fond (Flora)

```
Photorealistic cinematic photograph, {SCÈNE}. The main subject is placed in the {CÔTÉ_SUJET} third of a square
frame; the {CÔTÉ_TEXTE} half is calm, uncluttered negative space ({ESPACE_CALME}) with soft bokeh, suitable for
overlaying text later. {LUMIÈRE}. Shallow depth of field, rich natural colors, high dynamic range, fine detail,
professional DSLR, 50mm lens, inspirational and peaceful mood.
Absolutely no text, no letters, no words, no numbers, no watermark, no logo, no signature, no frame, no border.
No visible human faces.
```

- `{SCÈNE}` : traduire `idee_visuelle` en anglais, scène concrète et unique (un seul sujet fort).
- `{CÔTÉ_SUJET}` / `{CÔTÉ_TEXTE}` : `left`/`right` (sujet du côté opposé au texte).
- `{ESPACE_CALME}` : ciel, brume, eau floue, feuillage flou, mur de lumière… selon la scène.
- `{LUMIÈRE}` selon l'ambiance :
  - `doree` : *warm golden hour backlight, sun rays, amber and honey tones, slightly dark moody surroundings*
  - `verte` : *soft diffused morning light, lush deep greens, fresh dew, gentle highlights*
  - `bleue` : *cool early dawn light, soft blue and teal tones, mist, calm water reflections*
  - `nocturne` : *night scene, warm candle or starlight glow against deep blue-black darkness*

Interdits dans les fonds : visages humains reconnaissables, représentation de Jésus ou de Dieu, symboles d'autres
religions, sang, armes réalistes (une épée ou une armure symbolique au repos est admise), texte.
