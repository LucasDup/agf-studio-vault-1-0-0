---
id: spk-003
type: spike
title: "Copilot CLI accepte-t-il le jeton GitHub issu de la connexion OAuth de la plateforme et consomme-t-il la licence Copilot de l'utilisateur ?"
status: done
template_version: 1
requirements: [req-056]
depends_on: []
role: builder
---

# spk-003 · Copilot CLI accepte-t-il le jeton GitHub issu de la connexion OAuth de la plateforme et consomme-t-il la licence Copilot de l'utilisateur ?

## Description

Dans l'image de session (Copilot CLI 1.0.102, piloté par le Copilot SDK Java 1.0.25), `COPILOT_GITHUB_TOKEN` accepte-t-il le jeton d'accès remis à l'application GitHub de la plateforme après la connexion « Se connecter avec GitHub » de l'utilisateur (`adr-003`), avec quelles permissions, et l'usage est-il facturé à la licence Copilot de cet utilisateur et non à un compte technique ?
Le jeton fine-grained collé par l'utilisateur sur le poste (`adr-005`) est hors du périmètre (`spk-003#d2`).
C'est l'hypothèse non vérifiée derrière `adr-003` et `adr-024` (« non vérifié » dans l'architecture) ; elle bloque `sty-020` depuis le 2026-10-21, dont le critère `sty-020#c5` suppose que le CLI du conteneur s'authentifie auprès de Copilot avec ce jeton.
La réponse nourrit la révision d'`adr-003` et d'`adr-024` (jeton OAuth retenu, ou autre mode d'authentification du CLI), le calcul du coût par conversation (`out-001`) et la réponse au point (2) de `req-056` ; le spike est conduit dans `agf-studio-back`, le product owner voulant exécuter l'essai avec le builder dans une session dédiée.

## Approche

Durée maximale : une demi-journée. À la fin, la meilleure réponse disponible est consignée, pas une réponse parfaite.

Le rapport est déposé dans l'inbox puis promu en source (`src-012`), sur le modèle de celui de `spk-001` : la question, ce qui a été fait, la réponse point par point, les écarts à remonter.
Les faits du rapport sont `[observé]` ; aucun jeton n'y figure, ni en clair ni tronqué, et les journaux sont expurgés avant dépôt.
L'essai se fait avec le compte GitHub du product owner, titulaire d'une licence Copilot, et un second compte sans licence Copilot pour le cas négatif.

1. Étape 1, obtenir les jetons à la main.
   Jeton de la connexion : enregistrer ou réutiliser une application de test (application GitHub OAuth, qui remet un `gho_`, ou GitHub App, qui remet un `ghu_`), obtenir un jeton d'accès par le flux d'appareil (device flow) ou par le flux Authorization Code, avec le périmètre (scope) ou les permissions minimaux puis élargis ; noter les périmètres demandés, ceux accordés (en-tête `X-OAuth-Scopes` de `GET /user`), l'application émettrice (`X-OAuth-Client-Id`) et si l'organisation GitHub de l'entreprise exige une autorisation SSO du jeton.
   Preuves : le type et le préfixe de chaque jeton, les périmètres ou permissions accordés, la réponse de `GET /user` (statut seulement) ; critère : chaque jeton existe et est identifié, sinon l'étape s'arrête et le motif est consigné.
2. Étape 2, lancer le CLI dans l'image épinglée avec chaque jeton.
   Dans l'image de session (`adr-020`, `adr-024`), avec seul `COPILOT_GITHUB_TOKEN` fourni, par l'entrée standard comme sur le poste (`adr-005`) : une demande simple en mode non interactif, puis la même demande pilotée par le Copilot SDK Java 1.0.25, pour chaque cas : jeton de la connexion avec le périmètre ou les permissions minimaux, avec le périmètre élargi, jeton du compte sans licence Copilot.
   Preuves : le statut de sortie du CLI et son message d'erreur par cas, la réponse du modèle, la version du CLI et du SDK affichée, et, après le lancement, la liste des fichiers créés ou modifiés hors de `COPILOT_HOME` et la présence du jeton dans les fichiers de `COPILOT_HOME`, dans l'environnement du conteneur (`docker inspect`) et dans les journaux.
   Critère de réussite d'un cas : le CLI répond au message sans interaction ; critère d'échec : un refus d'authentification, ou une réponse obtenue seulement après une connexion interactive.
3. Étape 3, lire la page d'usage et de facturation Copilot de l'utilisateur.
   Relever, avant et après les essais de l'étape 2, les requêtes premium et l'usage affichés sur la page de facturation Copilot du compte de l'utilisateur, ainsi que ceux d'un compte technique ou de l'organisation, s'il existe.
   Preuves : des captures datées des pages avant et après, le nombre de requêtes lancées par cas et le « AI Credits » affiché par le CLI à chaque run (comme à `spk-001`).
   Critère de réussite : l'usage du compte de l'utilisateur augmente du nombre de requêtes lancées, et celui du compte technique ou de l'organisation n'augmente pas ; critère d'échec : l'usage est imputé ailleurs, ou n'est visible nulle part.
4. Validation : l'Architect accepte la réponse et ses conséquences pour `adr-003` et `adr-024` ; le product owner accepte le périmètre et les permissions retenus pour le jeton de la connexion.

Réponse suffisante : pour le jeton de la connexion, on peut dire si le CLI s'authentifie, avec quels périmètres ou permissions au minimum, si l'usage est imputé à la licence Copilot de l'utilisateur, et si le jeton reste hors de tout fichier extérieur à `COPILOT_HOME`.

## Critères d'acceptation

1. **L'authentification du CLI est établie pour le jeton de la connexion, avec les périmètres et permissions requis**
   Vérification : le tableau cas par cas (type de jeton, périmètres ou permissions, résultat, message d'erreur) est dans le rapport (`src-012`), avec les journaux expurgés du CLI
2. **L'imputation de l'usage à la licence Copilot de l'utilisateur est constatée ou réfutée**
   Vérification : les captures avant et après de la page d'usage et de facturation Copilot, rapprochées du nombre de requêtes lancées, sont jointes au rapport
3. **Le jeton reste dans l'état volatil du CLI, sans fichier écrit hors de `COPILOT_HOME`**
   Vérification : la liste des fichiers modifiés par un run et la recherche du jeton dans `COPILOT_HOME`, l'environnement du conteneur et les journaux sont dans le rapport
4. **La réponse et ses conséquences sont consignées là où `sty-020` les trouvera**
   Vérification : une décision de `ftr-002` ou de ce spike la consigne, et les ADR à réviser (`adr-003`, `adr-024`) y sont nommés
5. **Les personnes qui doivent l'accepter l'ont fait**
   Vérification : l'Architect et le product owner sont cités par rôle, avec la date, dans cette décision

## Références

- ftr-002 : la feature qui contient le spike
- sty-020 : story bloquée depuis le 2026-10-21, que la réponse débloque (`sty-020#c5`)
- spk-001 : le spike précédent et son rapport du 2026-10-21, étape A (jeton de l'utilisateur sur le poste, CLI 1.0.102)
- spk-002 : le SSO de l'entreprise pour la connexion GitHub OAuth depuis le poste
- adr-003 : connexion par GitHub OAuth avec les comptes gérés de l'entreprise
- adr-005 : sur le poste, jeton GitHub fine-grained collé (hors du périmètre, `spk-003#d2`)
- adr-020 : versions épinglées du CLI, du SDK et de la méthode
- adr-024 : jeton GitHub de l'utilisateur dans `COPILOT_GITHUB_TOKEN` du conteneur Copilot CLI
- req-056 : seuil de faisabilité du harnais, point (2)

## Décisions

- **d1** · 2026-10-31 · Passage au statut ready confirmé : La checklist est validée. ; La description nomme la question, qui attend la réponse et la décision qu'elle alimente. ; L'approche fixe une durée limitée et ce à quoi ressemble une réponse suffisante. ; Chaque critère d'acceptation a une ligne `Vérification :` qui dit où se trouve la preuve. ; L'analyste a relu le spike avec l'utilisateur.
  - Raison : confirmé par product owner
  - Décidé par : product owner
- **d2** · 2026-10-31 · Le spike ne porte plus que sur la connexion « Se connecter avec GitHub » : le point (b), le personal access token fine-grained collé sur le poste (adr-005), est retiré du périmètre. [déclaré]
  - Raison : Le product owner veut un fonctionnement simple, « se connecter avec GitHub » et rien d'autre ; le token collé à la main n'est pas le mode visé pour la plateforme.
  - Alternatives écartées : Tester aussi trois fine-grained (avec et sans « Copilot Requests », de l'organisation) : écarté, adr-005 reste un repli sur le poste que ce spike ne tranche pas.
  - Décidé par : product owner
- **d3** · 2026-10-31 · Réponse du spike : le CLI 1.0.102 s'authentifie avec un jeton `ghu_` de GitHub App sans périmètre, par COPILOT_GITHUB_TOKEN seul, et le jeton n'a été trouvé dans aucun fichier de l'état du CLI [observé] ; l'usage est imputé à la licence de l'utilisateur [déclaré] ; le jeton remis à l'application de la plateforme, le compte sans licence et le pilotage par le SDK Java ne sont pas essayés. Elle touche adr-003 (préciser OAuth app ou GitHub App), adr-024 (hypothèse tenue pour un `ghu_`, à prouver avec le jeton de la plateforme) et sty-020 (critère c5). Détail : src-012. Acceptée par le product owner ; l'acceptation de l'Architect reste à venir.
  - Raison : Le product owner accepte le spike sur une preuve partielle et demande de consigner les limites telles quelles.
  - Décidé par : product owner
- **d4** · 2026-10-31 · Passage au statut done confirmé : Chaque critère d'acceptation a été vérifié, et sa ligne `Vérification :` pointe vers l'endroit où se trouve le résultat. ; La réponse est enregistrée là où les tickets en attente peuvent la trouver (un ADR dans l'architecture, une décision dans la feature, ou une décision du spike). ; Les personnes qui doivent accepter la réponse l'ont acceptée, par rôle, dans l'historique des décisions.
  - Raison : confirmé par product owner
  - Décidé par : product owner
