# Verset du Jour – ARN Ministries

Publication quotidienne (vers 7 h 30) : une image carrée + un texte de méditation, en français, Louis Segond 1910.

## Chaîne de production

1. Skill `verset-du-jour-contenu` → choisit le verset, rédige `texte.txt` et `fiche.json`.
2. Skill `verset-du-jour-visuel` → génère le fond (Flora) et compose `verset-du-jour.png`.

Pour « prépare le verset du jour » sans autre précision : enchaîner les deux skills pour la date du jour.

## Dossiers

- `Publications/AAAA-MM-JJ/` : un dossier par jour (`texte.txt` à copier dans WhatsApp, `verset-du-jour.png` à publier).
- `Publications/historique.csv` : tous les versets publiés (évite les répétitions).
- `Exemples/` : publications d'origine qui ont servi de modèle de style. Ne pas modifier.

## Exécution dans le cloud (tâche planifiée)

Depuis décembre 2026, la tâche du matin tourne dans le cloud, ordinateurs éteints. Le projet vit dans le
dépôt GitHub privé `chris-Poaty/verset-du-jour` ; c'est lui qui garde l'historique d'un jour à l'autre.

- **Date** : toujours la date de Libreville : `TZ=Africa/Libreville date +%F` (le serveur est en UTC).
- **Réseau** : seuls `api.getbible.net` (texte LSG via `lsg.py`) et `media.flora.ai` (téléchargement du fond)
  sont nécessaires. Si l'un des deux est refusé par le proxy, s'arrêter et le signaler : ne jamais chercher une
  autre source et ne jamais écrire le verset de mémoire.
- **Chrome** : `/usr/bin/google-chrome` est déjà présent ; `composer.py` le trouve seul. Avenir Next n'existe pas
  sous Linux : le rendu utilise Montserrat (écart quasi invisible).
- **Livraison** :
  1. `git add Publications` puis `git commit -m "Verset du jour AAAA-MM-JJ"` et `git push origin main`
     (en cas de refus parce que le dépôt a avancé : `git pull --rebase` puis nouveau `push`).
  2. Envoyer `verset-du-jour.png` et `texte.txt` à l'utilisateur (SendUserFile), puis le texte complet en message.
  3. Ne rien publier en ligne, n'envoyer aucun e-mail ni message à quiconque d'autre.
