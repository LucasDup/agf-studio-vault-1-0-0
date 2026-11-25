---
id: adr-020
type: adr
title: "La session n'ouvre que le super agent, qui prend la voix des autres agents, et n'autorise sans approbation que la lecture, l'écriture dans vault/ et agf-method ou uv épinglés ; agf-git est désactivé"
status: accepted
template_version: 1
kind: decision
supersedes: null
accepted_on: 2026-11-01
decided_by: "Architect, avec le product owner d'agf-studio"
review_before: null
---

# adr-020 · La session n'ouvre que le super agent, qui prend la voix des autres agents, et n'autorise sans approbation que la lecture, l'écriture dans vault/ et agf-method ou uv épinglés ; agf-git est désactivé

## Porte sur

cap-super-agent, cap-administration, ftr-011, agf-studio-back

## Empêche

Un changement d'agent qui redémarre la session et perd le contexte ; une méthode absente de l'image de session ; un filtre de préfixe qui laisse passer un autre exécutable ou une commande enchaînée ; une sauvegarde git faite par l'agent.

## Règle

**Un agent, plusieurs voix.** La session d'une conversation s'ouvre avec le seul super agent. La configuration d'agf-method de l'espace (`custom/`) étend le Supervisor pour qu'il prenne la voix et les principes de l'agent concerné (PM, Business Analyst, Architect, UX Designer) et exécute ses skills ; le message affiche la voix prise. Cet écart avec le Supervisor de la méthode, qui n'écrit aucun artefact, est remonté en feedback à agf-method et la personnalisation est remplacée par la version de la méthode qui le permettra.

**Permissions.** Le gestionnaire du SDK ne demande jamais d'approbation interactive. Il approuve `read` dans `vault/` et `code/`, `write` dans `vault/` seul. Un `shell` doit être une seule invocation de l'exécutable exact `agf-method` ou `uv`, résolu vers le binaire épinglé de l'image ; un chemin absolu n'est admis que s'il désigne ce binaire. Sont refusés : composition, substitution de commande, exécution imbriquée par le shell, redirection vers un fichier ; l'entrée standard littérale (here-string, here-document cité) est permise. Ni `agf-method-autre`, ni `uvx`, ni `sh -c`, ni un préfixe de texte ne valent autorisation. Le refus explique en français la famille attendue. Jamais `--allow-all` ni `--allow-all-tools`.

**Le filtre n'est pas le confinement.** La famille `uv` exécute les scripts des skills ; elle ne borne pas le code. Le confinement est celui du conteneur du CLI (adr-024) : `vault/` seul inscriptible, `code/` en lecture seule, ni jeton GitLab, ni clé de chiffrement, ni MongoDB. Ses seuls secrets sont ceux de l'utilisateur de la conversation, par le canal d'adr-024 : un secret monté sur Kubernetes, l'entrée standard sur le poste (adr-025). Sur le poste, tant que la feature qui livre l'auxiliaire git sur Docker n'est pas faite (adr-025), `vault/` désigne le worktree monté du conteneur de session, seul inscriptible ; le reste du confinement est le même. Aucun changement de fournisseur, de modèle ou de facturation.

**agf-git désactivé.** Il l'est dans la configuration effective de la session et absent des skills chargeables ; les commandes de sauvegarde de la méthode sont refusées ; les autres skills restent. Commits, push et fusions sont faits par l'auxiliaire git, sur ordre du back end (adr-024) ; sur le poste, jusqu'à la livraison de l'auxiliaire sur Docker (adr-025, adr-009), le back end commite encore lui-même.

**Versions épinglées, vérifiées au démarrage.** L'image installe Copilot CLI, `uv` et agf-method à des versions épinglées (Pile technique). Avant d'ouvrir le CLI, le démarrage vérifie ces versions et que le `agf-method/manifest.toml` du vault annonce la version d'agf-method de l'image, la lecture des définitions du vault, une invocation structurée de la méthode et ces trois effets sur agf-git. Une divergence refuse le démarrage avec une erreur explicite, sans installation flottante en session. Une instruction de prompt ne tient pas lieu de contrôle.

## Pourquoi

prd#d34, product owner d'agf-studio [déclaré] (2026-10-20) : changer d'agent par un sélecteur perdrait le contexte. Le Supervisor oriente et n'écrit pas ; `agf-customize` étend un agent dans `custom/` [document] (agf-method/help/agents.md, customization.md). Risque : un agent cumule quatre rôles ; à mesurer sur le taux de bonnes réponses (garde-fou de out-001).

Une liste exacte couvre les appels nécessaires sans autorisation globale ; l'analyse du shell évite de l'élargir par inadvertance. [observé] Démonstration réelle du 2026-11-01 avec le vrai CLI en conteneur (sty-086#d5) : écriture hors du dossier, commande composée et exécutable non épinglé refusés avec leur raison, sans approbation ; écriture permise dans le dossier de travail ; manifeste d'une autre version refusé au démarrage.
