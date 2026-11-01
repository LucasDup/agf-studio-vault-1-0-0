---
id: src-006
type: source
title: "Rapport du spike spk-001"
status: active
template_version: 1
origin: document
dated: 2026-10-21
from: "inbox/spike-spk-001/rapport-2026-10-21.md"
sha256: "df5c61e14dea9dd19967f717fd81bc8b01c565950be2d8c0d1a4cc1108482e95"
author: "architecte, Agentic Factory"
replaces: null
---

# src-006 · Rapport du spike spk-001

## Résumé

### Ce que dit le document

- à préciser

### Pistes

- à préciser

### Questions ouvertes

- à préciser

## Texte promu

```text
# spk-001 · Rapport du prototype · 2026-10-21

Rapport du coordinateur, qui a conduit le spike par délégation du product owner d'agf-studio le 2026-10-21 soir, sur le poste du product owner. Les faits sont `[observé]` ; les fichiers cités sont dans ce dossier (`inbox/spike-spk-001/`). Rien n'a été écrit dans le vault réel : chaque étape a tourné sur un clone jetable du vault.

## 1. La question

`spk-001` : le Copilot SDK Java peut-il piloter un Copilot CLI lancé dans un conteneur de session, qui charge le super agent et les skills d'agf-method du vault et écrit un artefact sans approbation d'outil à la main ? Les quatre points de `req-056` et de `architecture#q30` : (1) le CLI charge les agents et les skills du vault ; (2) les politiques de l'organisation GitHub autorisent le CLI et les modèles, du poste puis d'EKS ; (3) un CLI en conteneur piloté à distance par le SDK Java ; (4) les conditions d'utilisation.

## 2. Ce qui a été fait

Même demande à chaque étape, en mode headless, avec l'agent `agf-super-agent` et la liste d'autorisations de la méthode (`shell(uv:*)` et `write`, `adr-099`), modèle `claude-haiku-4.5` : « Headless run. Use the skill `agf-opportunity` for this request: « Le product owner d'agf-studio a demandé […] de pouvoir exporter la liste des repositories liés d'un espace en CSV […] » Write the opportunity with the vault's scripts and end with the structured headless result. »

| Étape | Dispositif | Résultat | Durée et coût affichés par le CLI |
|---|---|---|---|
| A | Copilot CLI 1.0.102 en mode `-p` sur le poste, dans un clone du vault, jeton de l'utilisateur par `COPILOT_GITHUB_TOKEN` | `opp-029` écrit par le skill : l'ID par `ids.py`, le corps par l'outil d'écriture du CLI depuis le template, puis `memlog.py`, `check.py` et `logs.py` ; `check.py` à zéro ; aucune approbation demandée | 56 s ; « AI Credits 16.42 » ; 704 k jetons en entrée dont 642 k en cache |
| B | Même CLI dans un conteneur (`container/Dockerfile` : `node:22-bookworm`, `uv`, `git`, utilisateur non root 10001), le clone monté sur `/work`, seul le jeton de l'utilisateur passé par variable d'environnement, aucun autre secret | `opp-029` écrit dans le clone monté, `check.py` à zéro ; aucune approbation demandée | 59 s ; « AI Credits 19.65 » ; 932 k jetons en entrée dont 863 k en cache |
| C | Copilot SDK Java 1.0.25 (`java/`, Maven `com.github:copilot-sdk-java`) qui lance et pilote le CLI 1.0.102 (`setCliPath`), espace de travail = le clone, `setAgent("agf-super-agent")`, un `PermissionHandler` qui n'approuve que `read`, `write` et `shell` commençant par `uv ` et refuse le reste | super agent chargé (`SubagentSelectedEvent`), skill chargé (`SkillInvokedEvent`), `opp-029` écrit, `check.py` à zéro ; 8 lectures, 10 commandes `uv` approuvées, 2 commandes refusées ; aucune approbation humaine | environ 2 min |

Journaux : réduits, `stage-a-cli.log` (les outils appelés par le CLI) et `stage-c-java-sdk.log` (chaque demande d'approbation et sa réponse) ; complets, `stage-a-cli-full.log`, `stage-b-container-full.log` et `stage-c-java-sdk-full.log` (les événements du SDK, dont `SubagentSelectedEvent` et `SkillInvokedEvent`, les commandes entières et la commande `uv run … <<< '…'`), et `stage-a-cli-managed-settings.log` (la ligne « managed policy absent » du journal du CLI). Relecture de l'Architect le 2026-10-21 : réponse acceptée avec réserves (rapport 11 de la coordination), reprises dans `ftr-002` et `adr-099`.

## 3. Réponse aux quatre points

1. **Le CLI charge les agents et les skills du vault : tenu.** Les trois étapes ont chargé `agf-super-agent` depuis `.github/agents/` et le skill `agf-opportunity` depuis `.github/skills/` du répertoire de travail, sans configuration sur le poste ; le SDK Java les a aussi reçus par `setAgentDirectories` et `setSkillDirectories`.
2. **Les politiques de l'organisation GitHub : tenu depuis le poste, non prouvé depuis EKS.** Le jeton de l'utilisateur, passé par variable d'environnement et jamais écrit, a suffi au CLI sur le poste et dans le conteneur ; le journal du CLI dit « managed policy absent », donc aucune politique gérée ne bornait cette session ; le modèle `claude-haiku-4.5` était autorisé. Depuis EKS, avec les restrictions d'IP de l'organisation, rien n'a été essayé : c'est le point à prouver au déploiement partagé (`architecture#q28`).
3. **Un CLI en conteneur piloté par le SDK Java : tenu en deux moitiés, la jonction reste à faire.** Le SDK Java pilote bien un CLI qu'il lance lui-même (étape C, connexion stdio) ; un CLI tourne bien en conteneur non root avec le seul jeton de l'utilisateur (étape B). Le cas visé par `adr-083`, le SDK dans le pod du back end et le CLI dans un autre conteneur, passe par `CopilotClientOptions.setCliUrl(host:port)` et un CLI lancé en serveur dans le conteneur : l'API existe dans le SDK, elle n'a pas été exercée ce soir.
4. **Les conditions d'utilisation : hors d'un spike.** À lire par le product owner ; rien de technique ne les tranche.

## 4. Ce que le prototype apprend sur la politique d'approbation (`adr-099`, `ftr-002#q4`)

- La liste de la méthode tient : `shell(uv:*)` et `write` suffisent aux skills, à une condition que le CLI applique seul mais que le SDK laisse au back end : les **lectures** (`read` : lecture d'un fichier, `glob`, liste d'un dossier) sont des demandes d'approbation à part, que le gestionnaire doit approuver dans le répertoire de travail ; sans cela l'agent s'arrête (premier essai de l'étape C).
- Outils refusés par le gestionnaire et contournés par l'agent : `find … | head` (remplacé par `glob`), `echo '…' | uv run …` (remplacé par `uv run … <<< '…'`, qui commence par `uv` et passe). Le refus avec un message en français a suffi à l'agent pour changer de voie.
- Une commande `uv run … <<< '…'` ou `uv run … << 'EOF'` passe le filtre « commence par `uv` » tout en portant un texte arbitraire : le filtre borne le programme lancé, pas ses entrées ; c'est conforme à l'intention d'`adr-099`, l'isolation du conteneur restant le filet.
- Le CLI version 0.0.354, celle installée sur le poste avant ce soir, n'avait ni mode serveur ni chargement des agents par `--add-dir` : le back end doit épingler une version récente du CLI (1.0.102 ce soir) et du SDK (1.0.25).

## 5. Écarts avec la méthode, à remonter

- À l'étape C, l'agent a sauté `memlog.py init` après une erreur de JSON et a terminé par `agf-git` (`vault_git.py save`, commit `7d65157` dans le clone), alors que `agf-method/headless.md` dit qu'un run headless ne sauvegarde rien ; la phrase « Headless run » du prompt ne suffit pas toujours : le back end devra passer la règle headless en instruction de session, pas seulement dans le message.
- Le CLI affiche « AI Credits » et des jetons par run : à relier à `kpi-001` et à la mesure d'usage (`cap-mesure-usage`) pour suivre le coût par conversation.

## 6. Réponse suffisante

Au sens du spike (« la meilleure réponse disponible, pas une réponse parfaite ») : le Copilot SDK Java est un harnais tenable pour `ftr-002`. Les points 1 et 2 sont tenus depuis le poste ; le point 3 est tenu pour le pilotage et pour le conteneur séparément, la jonction à distance (`setCliUrl`) étant la première chose que la story traceur `sty-020` doit faire ; le point 2 depuis EKS et le point 4 restent ouverts et ne bloquent pas la tranche locale.
```
