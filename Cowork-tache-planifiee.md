# Tâche planifiée – Verset du Jour (cloud)

## Réglages

- **Nom** : Verset du Jour – ARN Ministries (cloud)
- **Fréquence** : tous les jours, 7 h 00, heure de Libreville
- **Ordinateur** : aucun (la tâche tourne dans le cloud)
- **Connecteurs** : Flora, Claude Code Remote (accès au dépôt GitHub)
- **Domaines autorisés** (Paramètres > Capacités) : `api.getbible.net`, `media.flora.ai`

L'ancienne tâche liée au MacBook est désactivée ; ne pas la réactiver en même temps que celle-ci, sinon deux
images seraient payées le même jour.

## Instructions de la tâche

```
Tu prépares la publication « Verset du Jour » d'ARN Ministries pour la date d'aujourd'hui à Libreville (obtenue avec : TZ=Africa/Libreville date +%F). Tout se fait en français. Cette tâche tourne déjà selon un calendrier : ne crée ni ne modifie aucune tâche planifiée.

Projet : dépôt GitHub privé chris-Poaty/verset-du-jour. Rattache-le avec l'outil add_repo (owner chris-Poaty, repo verset-du-jour, accès push), clone-le comme il l'indique, puis travaille uniquement à la racine de ce clone. Commence par lire CLAUDE.md (section « Exécution dans le cloud » comprise), puis suis dans l'ordre les deux skills du projet en lisant directement leurs fichiers :
1. .claude/skills/verset-du-jour-contenu/SKILL.md (et ses fichiers references/)
2. .claude/skills/verset-du-jour-visuel/SKILL.md (et ses fichiers references/)

Règles fixes :
- Traduction : Louis Segond 1910 uniquement, texte toujours obtenu avec scripts/lsg.py, jamais de mémoire. Si api.getbible.net est refusé, arrête-toi et signale-le.
- Thème selon le jour : lundi Foi, mardi Espoir, mercredi Encouragement, jeudi Délivrance, vendredi Victoire, samedi Bénédiction, dimanche le thème le moins publié sur les 14 derniers jours.
- Image : fond généré avec le connecteur Flora (projet prj_ns7647dwkd34b5vb6s7b474as58h2sgc, modèle t2i-elote-gateway, 1:1, 2K, une seule génération, au plus une nouvelle tentative si le fond est mauvais), téléchargé depuis media.flora.ai, puis texte posé par scripts/composer.py. Format carré 1080×1080.
- Mets à jour Publications/historique.csv comme indiqué dans les skills.

Reprise (ne rien payer deux fois) :
- Si Publications/AAAA-MM-JJ/texte.txt et fiche.json existent déjà dans le dépôt, ne réécris pas le texte : passe à la skill visuelle.
- Si flora_run.txt existe, le fond est déjà payé : réutilise ce run_id au lieu d'en générer un autre.
- Si verset-du-jour.png existe déjà, vérifie-le seulement, livre-le et fais le compte rendu.

Règles techniques :
- N'utilise jamais sleep ni aucune pause dans le terminal. Pour attendre Flora, avance sur l'étape suivante puis relis le résultat.
- Crée et modifie les fichiers avec les outils d'écriture de fichiers, pas avec des heredocs.

Vérifie l'image finale avant de terminer : texte exact, lisible, référence et signature ARN MINISTRIES présentes.

Livraison : commit et push du dossier Publications sur la branche main (message « Verset du jour AAAA-MM-JJ »), puis envoie verset-du-jour.png et texte.txt avec SendUserFile. Ne publie rien en ligne, n'envoie aucun e-mail ni message à quiconque.

Compte rendu final, court, avec SendUserMessage : thème, référence, contenu complet de texte.txt, coût Flora, et tout problème rencontré.
```
