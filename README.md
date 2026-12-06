# Mein Deutschkurs

Cours d'allemand niveau A2, interactif, conçu comme un Artifact Claude : une seule page HTML, sans build ni dépendance (hors la police Google Fonts).

## Contenu

- **Aujourd'hui** : « Session du matin » de 10 minutes qui mélange cartes, dictées, phrases Wo/Wohin, grammaire et shadowing. Série de jours.
- **Leçons** : vocabulaire par thème (dont 50 expressions toutes faites), grammaire 1 à 14, textes du cours.
- **Cartes** : répétition espacée (boîtes de Leitner), réponse tapée FR→DE, phrases à trous, notation Raté / Difficile / Facile.
- **Wo / Wohin** : atelier datif / accusatif en deux temps.
- **Écoute** : dictées, dialogues familiaux avec formes orales (nich, haste, ham wa…).
- **Parler** : shadowing et jeux de rôle en allemand avec Claude.
- **Quiz** et **Écrire** : questions à choix multiple, production écrite corrigée par Claude.
- **Progression** : statistiques, sauvegarde par code, synchronisation entre appareils, réglage d'immersion (Français, Bilingue, Deutsch).

## Fichiers

- `deutschkurs.html` : source de la page, sans balises `<html>`, `<head>` ou `<body>` (le format attendu par l'outil Artifact). C'est le seul fichier à modifier.
- `index.html`, `sw.js` : générés par `python3 tools/build.py`. Page complète, installable sur iPhone et utilisable hors ligne. Relancer le script après chaque modification de `deutschkurs.html`.
- `manifest.webmanifest`, `icons/` : nom, couleurs et icône de l'application.

## Installer sur l'écran d'accueil de l'iPhone

1. Ouvrir l'adresse HTTPS où `index.html` est publié, **dans Safari** (les autres navigateurs iOS n'ajoutent pas l'application à l'écran d'accueil).
2. Toucher le bouton Partager, puis « Sur l'écran d'accueil », puis « Ajouter ».
3. Lancer l'application depuis l'icône : elle s'ouvre en plein écran et fonctionne sans réseau après le premier chargement.

La progression est enregistrée dans l'application elle-même (`localStorage`). Elle n'est pas partagée avec la version Artifact : pour la transférer, utiliser « Exporter un code » puis « Importer » dans l'onglet Progression.

## Fonctionnement

Dans Claude, la page déclare les capacités `tts`, `sample`, `dictation`, `db` et `user` : voix, jeux de rôle et corrections, micro, synchronisation privée de la progression. Hors de Claude (navigateur ou application installée), la progression reste dans l'appareil, la voix passe par celle de l'appareil, et les fonctions qui dépendent de Claude (jeux de rôle, correction écrite, micro du shadowing) sont indisponibles.

Pour ajouter du contenu, modifier les tableaux de données en haut du script (`THEMES`, `LX`, `DICT`, `DIAL`, `GRAMMAR`). Ajoutez toujours les nouveaux éléments de `LX` et `DICT` à la fin : leur ordre fixe les identifiants de la progression enregistrée.
