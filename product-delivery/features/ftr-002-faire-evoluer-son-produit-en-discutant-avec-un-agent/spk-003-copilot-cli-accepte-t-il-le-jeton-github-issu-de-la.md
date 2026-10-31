---
id: spk-003
type: spike
title: "Copilot CLI accepte-t-il le jeton GitHub issu de la connexion OAuth de la plateforme et consomme-t-il la licence Copilot de l'utilisateur ?"
status: draft
template_version: 3
requirements: [req-056]
depends_on: []
role: builder
---

# spk-003 · Copilot CLI accepte-t-il le jeton GitHub issu de la connexion OAuth de la plateforme et consomme-t-il la licence Copilot de l'utilisateur ?

## Description

Dans l'image de session (Copilot CLI 1.0.102, piloté par le Copilot SDK Java 1.0.25), `COPILOT_GITHUB_TOKEN` accepte-t-il (a) le jeton d'accès remis à l'application GitHub OAuth de la plateforme après la connexion de l'utilisateur (`adr-041`) et (b) le jeton fine-grained collé par l'utilisateur sur le poste (`adr-064`), avec quelles permissions, et l'usage est-il facturé à la licence Copilot de cet utilisateur et non à un compte technique ?
C'est l'hypothèse non vérifiée derrière `adr-041` et `adr-083` (« non vérifié » dans l'architecture) ; elle bloque `sty-020` depuis le 2026-10-21, dont le critère `sty-020#c5` suppose que le CLI du conteneur s'authentifie auprès de Copilot avec ce jeton.
La réponse nourrit la révision d'`adr-041` et d'`adr-083` (jeton OAuth retenu, ou autre mode d'authentification du CLI), le calcul du coût par conversation (`kpi-001`) et la réponse au point (2) de `req-056` ; le spike est conduit dans `agf-studio-back`, le product owner voulant exécuter l'essai avec le builder dans une session dédiée.

## Approche

Durée maximale : une demi-journée. À la fin, la meilleure réponse disponible est consignée, pas une réponse parfaite.

Le rapport est déposé dans `inbox/spike-spk-003/rapport-<AAAA-MM-JJ>.md`, sur le modèle de celui de `spk-001` : la question, ce qui a été fait, la réponse point par point, les écarts à remonter.
Les faits du rapport sont `[observé]` ; aucun jeton n'y figure, ni en clair ni tronqué, et les journaux sont expurgés avant dépôt.
L'essai se fait avec le compte GitHub du product owner, titulaire d'une licence Copilot, et un second compte sans licence Copilot pour le cas négatif.

1. Étape 1, obtenir les jetons à la main.
   (a) Jeton OAuth : enregistrer ou réutiliser une application GitHub OAuth de test, obtenir un jeton d'accès par le flux d'appareil (device flow) ou par le flux Authorization Code, avec le périmètre (scope) minimal puis élargi ; noter les périmètres demandés, ceux accordés (en-tête `X-OAuth-Scopes` de `GET /user`) et si l'organisation GitHub de l'entreprise exige une autorisation SSO du jeton.
   (b) Jeton fine-grained : en créer un sur le compte de l'utilisateur, propriétaire de ressource = le compte, avec et sans la permission « Copilot Requests » ; en créer un autre dont le propriétaire de ressource est l'organisation.
   Preuves : le type et le préfixe de chaque jeton (`gho_`, `github_pat_`), les périmètres ou permissions accordés, la réponse de `GET /user` (statut seulement) ; critère : chaque jeton existe et est identifié, sinon l'étape s'arrête et le motif est consigné.
2. Étape 2, lancer le CLI dans l'image épinglée avec chaque jeton.
   Dans l'image de session (`adr-079`, `adr-083`), avec seul `COPILOT_GITHUB_TOKEN` fourni, par l'entrée standard comme sur le poste (`adr-064`) : une demande simple en mode non interactif, puis la même demande pilotée par le Copilot SDK Java 1.0.25, pour chaque cas : OAuth avec le périmètre minimal, OAuth avec le périmètre élargi, fine-grained avec « Copilot Requests », fine-grained sans, fine-grained de l'organisation, jeton du compte sans licence Copilot.
   Preuves : le statut de sortie du CLI et son message d'erreur par cas, la réponse du modèle, la version du CLI et du SDK affichée, et, après le lancement, la liste des fichiers créés ou modifiés hors de `COPILOT_HOME` et la présence du jeton dans les fichiers de `COPILOT_HOME`, dans l'environnement du conteneur (`docker inspect`) et dans les journaux.
   Critère de réussite d'un cas : le CLI répond au message sans interaction ; critère d'échec : un refus d'authentification, ou une réponse obtenue seulement après une connexion interactive.
3. Étape 3, lire la page d'usage et de facturation Copilot de l'utilisateur.
   Relever, avant et après les essais de l'étape 2, les requêtes premium et l'usage affichés sur la page de facturation Copilot du compte de l'utilisateur, ainsi que ceux d'un compte technique ou de l'organisation, s'il existe.
   Preuves : des captures datées des pages avant et après, le nombre de requêtes lancées par cas et le « AI Credits » affiché par le CLI à chaque run (comme à `spk-001`).
   Critère de réussite : l'usage du compte de l'utilisateur augmente du nombre de requêtes lancées, et celui du compte technique ou de l'organisation n'augmente pas ; critère d'échec : l'usage est imputé ailleurs, ou n'est visible nulle part.
4. Validation : l'Architect accepte la réponse et ses conséquences pour `adr-041` et `adr-083` ; le product owner accepte le périmètre et les permissions retenus pour le jeton OAuth.

Réponse suffisante : pour chacun des deux jetons, on peut dire si le CLI s'authentifie, avec quels périmètres ou permissions au minimum, si l'usage est imputé à la licence Copilot de l'utilisateur, et si le jeton reste hors de tout fichier extérieur à `COPILOT_HOME`.

## Critères d'acceptation

1. **L'authentification du CLI est établie pour chaque type de jeton, avec les périmètres et permissions requis**
   Vérification : le tableau cas par cas (type de jeton, périmètres ou permissions, résultat, message d'erreur) est dans le rapport `inbox/spike-spk-003/rapport-<AAAA-MM-JJ>.md`, avec les journaux expurgés du CLI
2. **L'imputation de l'usage à la licence Copilot de l'utilisateur est constatée ou réfutée**
   Vérification : les captures avant et après de la page d'usage et de facturation Copilot, rapprochées du nombre de requêtes lancées, sont jointes au rapport
3. **Le jeton reste dans l'état volatil du CLI, sans fichier écrit hors de `COPILOT_HOME`**
   Vérification : la liste des fichiers modifiés par un run et la recherche du jeton dans `COPILOT_HOME`, l'environnement du conteneur et les journaux sont dans le rapport
4. **La réponse et ses conséquences sont consignées là où `sty-020` les trouvera**
   Vérification : une décision de `ftr-002` ou de ce spike la consigne, et les ADR à réviser (`adr-041`, `adr-083`) y sont nommés
5. **Les personnes qui doivent l'accepter l'ont fait**
   Vérification : l'Architect et le product owner sont cités par rôle, avec la date, dans cette décision

## Références

- ftr-002 : la feature qui contient le spike
- sty-020 : story bloquée depuis le 2026-10-21, que la réponse débloque (`sty-020#c5`)
- spk-001 : le spike précédent et son rapport du 2026-10-21, étape A (jeton de l'utilisateur sur le poste, CLI 1.0.102)
- spk-002 : le SSO de l'entreprise pour la connexion GitHub OAuth depuis le poste
- adr-041 : connexion par GitHub OAuth avec les comptes gérés de l'entreprise
- adr-064 : sur le poste, jeton GitHub fine-grained collé
- adr-079 : versions épinglées du CLI, du SDK et de la méthode
- adr-083 : jeton GitHub de l'utilisateur dans `COPILOT_GITHUB_TOKEN` du conteneur Copilot CLI
- req-056 : seuil de faisabilité du harnais, point (2)
