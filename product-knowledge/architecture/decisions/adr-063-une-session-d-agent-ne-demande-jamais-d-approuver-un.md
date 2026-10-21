---
id: adr-063
type: adr
title: "Une session d'agent ne demande jamais d'approuver un outil : le gestionnaire de permissions approuve la lecture, l'écriture et les commandes uv, refuse le reste avec une raison lisible, et l'isolation du conteneur reste le filet"
status: accepted
template_version: 1
kind: decision
supersedes: adr-059
---

# adr-063 · Une session d'agent ne demande jamais d'approuver un outil : le gestionnaire de permissions approuve la lecture, l'écriture et les commandes uv, refuse le reste avec une raison lisible, et l'isolation du conteneur reste le filet

## Porte sur

cap-super-agent, cap-nfr

## Empêche

Une session d'agent bloquée sur une demande d'approbation d'outil qu'aucun écran d'agf-studio ne porte, un Copilot CLI lancé avec tous les outils autorisés, ou une session qui s'arrête parce que ses lectures ne sont pas approuvées.

## Règle

Le gestionnaire de permissions que le back end donne à la session du Copilot SDK Java approuve trois familles de demandes et refuse tout le reste : (1) `read`, soit les lectures de fichiers que le CLI fait lui-même, y compris `glob` et la liste d'un dossier, dans le worktree de la conversation ; (2) `write` ; (3) `shell` dont la commande commence par `uv ` (shell(uv:*), la liste de agf-method/help/copilot.md). Toute autre demande est refusée avec une raison en français que l'agent peut lire et qui lui suffit pour changer de voie. La session ne demande jamais à l'utilisateur d'approuver un outil, aucun écran d'agf-studio ne portant cette approbation ; --allow-all-tools et --allow-all sont exclus. Le filtre « commence par uv » borne le programme lancé, pas ses entrées : une commande `uv run … <<< '…'` ou `uv run … << 'EOF'` passe avec un texte arbitraire, et c'est conforme à l'intention ; l'isolation du conteneur de session (req-031, adr-046) reste le filet de sécurité, pas la politique. Revue du 2026-10-21, après le spike spk-001.

## Pourquoi

[observé] (inbox/spike-spk-001/rapport-2026-10-21.md, §4 ; inbox/spike-spk-001/java/src/main/java/spike/Main.java ; inbox/spike-spk-001/stage-c-java-sdk.log) : sous Copilot CLI 1.0.102 piloté par le Copilot SDK Java 1.0.25, le CLI n'approuve seul que ses lectures en mode `-p` ; sous le SDK, elles sont des demandes à part, et le premier essai s'arrêtait faute de les approuver. Le log de l'étape C montre 8 lectures et 10 commandes `uv` approuvées, et deux commandes refusées puis contournées par l'agent : `find … | head` (remplacée par `glob`) et `echo '…' | uv run …` (remplacée par une forme `uv run`). Que le here-string passe le filtre est une affirmation du rapport : le log réduit tronque les commandes et n'en montre pas le texte [hypothèse]. La règle de départ est [déclaré] (product owner d'agf-studio, 2026-10-21) dans adr-059, dont ce texte reprend le principe et le complète des observations du spike ; la liste de la méthode est [document] (agf-method/help/copilot.md). Le prototype a tourné avec un modèle seul (claude-haiku-4.5) et une seule demande (agf-opportunity) : les skills qui appellent d'autres outils que ces trois familles restent à observer au fil des stories [hypothèse]. Remplace adr-059.

## Depuis

2026-10-21

## Décidé par

exécution headless
