---
id: sty-086
type: story
title: "Démonstration réelle : le Copilot CLI en conteneur répond, sans jeton exposé, sous la politique headless"
status: done
template_version: 1
requirements: [req-056]
depends_on: [sty-020]
role: builder
repositories: [agf-studio-back]
---

# sty-086 · Démonstration réelle : le Copilot CLI en conteneur répond, sans jeton exposé, sous la politique headless

## Description

Sur un poste avec Docker et un jeton Copilot, l'équipe montre que le vrai Copilot CLI d'un conteneur de session répond, que le jeton reste secret et que la politique headless tient, ce que les tests de sty-020 ne prouvent qu'avec un faux lanceur et un faux client.

## Critères d'acceptation

- `req-056` — le point (1) du seuil, le Copilot CLI en conteneur piloté par le SDK, dans sa preuve réelle ; les points (2) et (4) restent portés par sty-020

1. **Le jeton Copilot n'est lisible ni dans le worktree, ni dans le journal, avec le vrai CLI** (`sty-086#c1`)
   **Étant donné** une session réelle ouverte à connexion éteinte, avec le jeton Copilot dans la variable `COPILOT_GITHUB_TOKEN` du back end
   **Quand** le conteneur de session se lance et que le vrai CLI répond à un message
   **Alors** le CLI du conteneur s'authentifie auprès de Copilot
   **Et** le jeton n'apparaît ni dans le worktree ni dans le journal
   **Et** la preuve est un compte rendu de démonstration (commandes lancées, sorties masquées), pas un test unitaire
2. **Le vrai CLI en conteneur est piloté à distance par le SDK** (`sty-086#c2`)
   **Étant donné** un Copilot CLI réel lancé en serveur dans un conteneur de session
   **Quand** le back end le pilote par setCliUrl
   **Alors** le SDK Java envoie le message à ce CLI, et la réponse revient par le flux de la conversation
3. **La politique headless est effective dans une session réelle** (`sty-086#c3`)
   **Étant donné** une session réelle ouverte sur le super agent avec la configuration d'adr-020
   **Quand** une écriture hors du worktree, une commande composée et un exécutable non épinglé sont demandés
   **Alors** chacun est refusé avec une raison lisible, sans approbation interactive ni allow-all
   **Et** les écritures dans le worktree et les exécutables agf-method ou uv épinglés sont permis
4. **La méthode installée est celle qui est épinglée, et le fichier écrit passe le contrôle** (`sty-086#c4`)
   **Étant donné** une image contenant réellement agf-method 0.11.0 et les versions épinglées par adr-020, vérifiées au démarrage, puis un skill qui écrit un artefact dans la session
   **Quand** la fin de workflow est demandée sur cette conversation
   **Alors** `agf-method check --paths` appliqué au fichier écrit ne rend aucune erreur
   **Et** une version absente ou divergente refuse explicitement le démarrage, sans installation flottante
5. **L'entrypoint reçoit le jeton Copilot par l'entrée standard et ne l'exporte que dans le processus du CLI** (`sty-086#c5`)
   **Étant donné** l'entrypoint du conteneur de session, lancé avec le jeton Copilot écrit sur son entrée standard
   **Quand** l'entrypoint démarre le CLI
   **Alors** le jeton est lu depuis l'entrée standard, sans argument ni variable posée avant le lancement
   **Et** le jeton n'est exporté que dans l'environnement du processus du CLI, pas dans celui de l'entrypoint ni d'un autre processus du conteneur

## À préserver

- À ne pas modifier : les fichiers du vault, que le code d'agf-studio n'écrit jamais.
- Cette story est la porte de recette de la tranche locale de ftr-002 : elle n'est pas un test unitaire et ne peut être faite que sur un poste avec Docker, l'image de session et un jeton Copilot.
- Le contrôle du fichier écrit à chaque réponse (ancien sty-020#c8) relève de la tranche plateforme (adr-024) ; en local, le contrôle se fait à la fin de workflow, selon la règle que la version locale suit encore (ARCHITECTURE.md, Écarts).

## Références

- sty-020 — les critères c5 à c9 d'origine, déplacés ici et renumérotés c1 à c5 (sty-020#c5 devient sty-086#c1, c6 devient c2, c7 devient c3, c8 devient c4, c9 devient c5)
- adr-024 — un conteneur par session d'agent (la version locale suit encore la règle remplacée telle qu'écrite : ARCHITECTURE.md, Écarts)
- adr-025 — le profil local, connexion éteinte : le jeton Copilot passe par l'entrée standard du conteneur
- adr-020 — politique effective et runtime méthode 0.11 acceptés
- adr-024 — le contrôle de cohérence de la plateforme (la version locale contrôle à la fin de workflow, règle remplacée suivie telle qu'écrite sur le poste : ARCHITECTURE.md, Écarts)
- `agf-studio-back:container/entrypoint.sh` — entrée du conteneur de session, non testée
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/agent/HeadlessPermissionPolicy.java` — politique couverte par des tests unitaires seulement

## Décisions

- **d1** · 2026-11-01 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst (mandat du product owner, story relue)
  - Décidé par : analyst (mandat du product owner, story relue)
- **d3** · 2026-11-01 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par analyst (mandat du product owner, après démonstration réelle 67 et 68)
  - Décidé par : analyst (mandat du product owner, après démonstration réelle 67 et 68)
_2 décisions remplacées, voir l'historique._

- **d5** · 2026-11-01 · Preuves et exceptions pour le passage à done. [observé] Démonstration réelle du 2026-11-01 avec le vrai Copilot CLI 1.0.102 en conteneur de session et le jeton du product owner, 4 tours d'agent (rapport 67), puis nouvel essai de la fin de workflow sans tour d'agent (rapport 68). c1 : le CLI répond « ok » ; l'environnement du conteneur (docker inspect) n'a ni COPILOT_GITHUB_TOKEN ni AGF_STUDIO_GIT_TOKEN ; la valeur du jeton est introuvable dans le worktree, les journaux du back et l'arbre des espaces. c2 : le conteneur publie un port local que le back pilote par le SDK (setCliUrl), flux start, text, end avec horodatages. c3 : écriture hors du dossier, commande composée et exécutable non épinglé refusés avec leur raison dans la réponse de l'agent, sans approbation, et l'écriture permise dans le worktree faite. c4 : le skill agf-opportunity écrit l’opportunity d’essai avec ses journaux ; agf-method check --paths ne rend aucune erreur ; une copie dont le manifeste dit 0.10.9 est refusée explicitement par attest.py ; la fin de workflow qui échouait en 409 check-error (cause : les journaux et la mémoire de session sous agf-method/ changeaient l'empreinte de contrôle de la méthode, correction du commit 57b4744) approuve le commit (201) et publie dans l'origin local (rapport 68). c5 : la variable du jeton n'existe que dans le processus du CLI (le processus 1 et son enfant natif) ; socat et les autres processus ne l'ont pas ; la ligne docker run du back n'a le jeton ni dans la valeur ni dans les noms, le jeton passant par l'entrée standard. Exceptions acceptées [déclaré] : l'essai de la fin de workflow après correction a été fait avec des fichiers de même forme écrits à la main (sans nouveau tour d'agent, pour ne pas dépasser les 4 tours autorisés) ; le critère c5 dit « pas dans celui de l'entrypoint » : avec exec, l'entrypoint devient le CLI, donc le processus 1 est le CLI ; l'écriture permise de c3 (agf-method, uv) n'est montrée que par le tour 4 ; les journaux de session sont publiés avec le commit (la question de les exclure est au product owner) ; la preuve de l'authentification https avec le jeton de publication reste l'essai manuel du product owner (sty-024#d14).
  - Raison : Remplace sty-086#d4 : un identifiant d’essai de la démonstration, absent du vault, faisait échouer le contrôle des liens.
  - Remplace : sty-086#d4
  - Décidé par : analyst
