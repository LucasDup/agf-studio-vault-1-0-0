---
id: adr-005
type: adr
title: "Exception : sur le poste, la connexion se fait par un jeton GitHub personnel collé, sans SSO"
status: accepted
template_version: 1
kind: exception
supersedes: null
accepted_on: 2026-10-22
decided_by: "Architect, avec le product owner d'agf-studio"
review_before: 2026-12-22
---

# adr-005 · Exception : sur le poste, la connexion se fait par un jeton GitHub personnel collé, sans SSO

## Porte sur

cap-acces, cap-super-agent, req-058, req-059, req-042, profil local connexion allumée (adr-025, `prd#d41`)

## Empêche

Deux unités qui classent autrement le même refus de GitHub ou revérifient le jeton à des moments différents ; un back end qui laisse le jeton sortir de sa mémoire ailleurs que vers les conteneurs de session de son utilisateur, ou par un canal écrit sur le disque.

## Règle

Le jeton accepté est un jeton GitHub fine-grained dont le propriétaire de ressource est le compte de l'utilisateur, avec la permission « Copilot Requests » [document] (documentation GitHub, authentification de Copilot CLI : un jeton fine-grained d'une organisation n'est pas accepté) ; un jeton qui ne commence pas par `github_pat_` est refusé avant tout appel (`github-token-classic`, req-058#ac3). Un tel jeton ne lit pas l'appartenance à l'organisation : sur le poste, la liste de logins de la configuration en tient lieu.

À la connexion, le back end appelle `GET /user`, avec un délai de 10 secondes `[hypothèse]`, et classe la réponse dans cet ordre : pas de réponse dans le délai, une réponse 5xx, ou un 403 ou un 429 qui porte `Retry-After`, `X-RateLimit-Remaining: 0` ou un message qui mentionne une limite secondaire, donnent `github-unavailable`, avec un `Retry-After` repris de GitHub, sinon calculé depuis `X-RateLimit-Reset`, sinon de 60 secondes (req-058#ac4) ; toute autre réponse qu'un 200 portant un `id` donne `github-token-rejected` (req-058#ac2).

Toute requête authentifiée dont la dernière vérification date de plus de 15 minutes `[hypothèse]` relance `GET /user` avec le même classement : `github-unavailable` répond 503 et garde la session (req-058#ac13) ; toute autre réponse que 200 ferme la session en 401 `session-expired` (req-058#ac8).

Le jeton reste dans la mémoire du back end le temps de la session. Il n'en sort que vers les conteneurs de session que cette session a lancés, comme jeton Copilot (adr-024) : il est écrit sur l'entrée standard du conteneur à son lancement, et l'entrypoint l'exporte en `COPILOT_GITHUB_TOKEN` dans le seul environnement du processus du CLI, jamais dans la configuration du conteneur, qui s'écrit sur le disque du poste ; ce canal est vérifié par la première story qui livre req-059#ac1. La fermeture d'une session, par déconnexion, expiration ou nouvelle connexion, efface son jeton et arrête les conteneurs qu'elle a lancés, en interrompant leurs tours comme « Interrompre » (req-051, req-059#ac7) ; les autres sessions du même login ne sont pas touchées ; une conversation reprise relance un conteneur avec le jeton de la session qui la reprend. Au démarrage, le back end arrête tout conteneur de session d'agf-studio qui lui a survécu. Le jeton n'est ni en base, ni dans un fichier, ni renvoyé par l'API, ni journalisé (req-032).

Connexion allumée, le back end refuse de démarrer si la configuration déclare un autre trigramme que `demo`.

Le front ne parle jamais à GitHub : la politique de sécurité du contenu du front limite `connect-src` à `'self'`.

## Pourquoi

Le product owner veut se connecter sur le poste avant la tranche partagée, avec un seul jeton pour la connexion et Copilot, et accepte de ne pas vérifier l'appartenance à l'organisation pour démarrer [déclaré] (`prd#d41`, product owner d'agf-studio, 2026-10-22). Un jeton fine-grained n'a qu'un propriétaire de ressource : « Copilot Requests » demande le compte, la lecture de l'appartenance demande l'organisation [document] (documentation GitHub : authentification de Copilot CLI, permissions des jetons fine-grained). Alternatives écartées : deux jetons collés, un de l'organisation pour l'appartenance et un du compte pour Copilot, plus lourd à saisir ; GitHub OAuth (adr-003) sur le poste, qui demande une application enregistrée et l'accord de l'entreprise.

## Portée de l'exception

S'écarte d'adr-003, pour le seul profil local connexion allumée (adr-025) et les seuls espaces déclarés dans la configuration du poste, sur trois points : la connexion par GitHub OAuth et le SSO de l'entreprise, remplacée par le jeton collé, contre `ck:7-securite#7-6-oidc-oauth2@6630f5f` (Authorization Code avec PKCE) ; le contrôle d'appartenance à l'organisation, supprimé ; l'habilitation par l'annuaire de l'entreprise (`prd#d28`), remplacée par la liste de logins de la configuration. Le profil partagé garde adr-003.

## Risque et parades

Un compte qui a quitté l'entreprise mais reste sur la liste entre encore dans l'espace : la liste est tenue par le product owner, relue à chaque contrôle d'accès (req-042#ac5), et l'exception ne vaut que pour le trigramme démo, ce que le démarrage impose. Le jeton ouvre Copilot : il ne sort de la mémoire du back end que vers les conteneurs de session de son utilisateur, qui ne montent que leur worktree (adr-024), par l'entrée standard du conteneur. L'entreprise peut interdire les jetons fine-grained ou exiger le SSO pour Copilot : spk-002 le vérifie, et sa réponse ou la date ci-dessous, la première qui arrive, déclenche la révision.

## À revoir avant le

2026-12-22
