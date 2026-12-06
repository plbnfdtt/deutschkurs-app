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

- `deutschkurs.html` : source de la page, sans balises `<html>`, `<head>` ou `<body>` (le format attendu par l'outil Artifact).

## Fonctionnement

Dans Claude, la page déclare les capacités `tts`, `sample`, `dictation`, `db` et `user` : voix, jeux de rôle et corrections, micro, synchronisation privée de la progression. Hors de Claude, la page s'ouvre dans un navigateur : la progression reste alors dans le navigateur (`localStorage`), la voix passe par celle du navigateur, et les fonctions qui dépendent de Claude (jeux de rôle, correction écrite) sont masquées.

Pour ajouter du contenu, modifier les tableaux de données en haut du script (`THEMES`, `LX`, `DICT`, `DIAL`, `GRAMMAR`). Ajoutez toujours les nouveaux éléments de `LX` et `DICT` à la fin : leur ordre fixe les identifiants de la progression enregistrée.
