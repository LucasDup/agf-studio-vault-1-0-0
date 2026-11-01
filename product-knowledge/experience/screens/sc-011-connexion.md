---
id: sc-011
type: screen
title: "Connexion"
status: draft
template_version: 1
journeys: [jrn-011, jrn-012]
prototype: null
---

# sc-011 · Connexion

## Rôle

Se connecter avec son compte GitHub d'entreprise : sur le poste, en collant un jeton GitHub fine-grained de son compte (`prd#d41`, `adr-005`, `req-058`) ; sur le serveur, par le SSO de l'entreprise (`prd#d30`, `ftr-001`)

## Accès depuis

L'adresse d'agf-studio, sans session ; la commande de déconnexion de la navigation y ramène, le champ du jeton vide (`req-058#ac5`)

## États

| ID | État | Traitement |
|---|---|---|
| st1 | Compte hors de l'organisation de l'entreprise | Message d'état qui dit que ce compte GitHub n'a pas accès à agf-studio ; aucun espace n'est montré (`adr-003`) |
| st2 | Jeton refusé par GitHub | Message d'état « GitHub a refusé ce jeton : il est invalide, révoqué ou expiré. » ; aucun espace n'est montré (`req-058#ac2`) `[hypothèse]` pour la phrase |
| st3 | Jeton classique | Message d'état qui demande un jeton fine-grained, qui commence par « github_pat_ », sans appel à GitHub (`req-058#ac3`) |
| st4 | GitHub injoignable | Message d'état « GitHub ne répond pas. Réessayez dans quelques instants. », qui ne dit pas que le jeton est refusé (`req-058#ac4`) `[hypothèse]` pour la phrase |
| st5 | Connecté sans aucun espace autorisé | Message d'état qui dit qu'il faut demander l'accès à l'espace ; aucun espace n'est montré (`req-042#ac3`) |
| st6 | Variante du poste | Le champ du jeton et le bouton « Se connecter » remplacent le bouton du SSO ; le champ masque la saisie et se vide après la connexion (`req-058#ac1`, `adr-005`) |
| st7 | Session de plus de 8 heures | Comme st8, la session a expiré (`req-058#ac7`) |
| st8 | Session expirée | Message d'état « Votre session a expiré. Collez de nouveau votre jeton. » au-dessus du champ vide (`req-058#ac8`, `req-058#ac11`) `[hypothèse]` pour la phrase |
| st9 | Champ vide | Message d'état qui demande un jeton, sans appel à GitHub (`req-058#ac9`) |
| st10 | Connexion éteinte | L'écran de connexion ne s'affiche pas : l'espace déclaré s'ouvre directement (sc-001), comme avant la connexion ; ni la commande de déconnexion ni la saisie des jetons GitLab de sc-013 ne sont proposées (`req-058#ac12`, `adr-025`) |
| st11 | GitHub injoignable à une revérification | Sur l'écran où l'action a été faite, l'action échoue avec un message d'état « GitHub ne répond pas. Réessayez dans quelques instants. » `[hypothèse]` pour la phrase, qui ne dit pas que la session a expiré ; la session reste ouverte (`req-058#ac13`, `adr-005`) |

## Éléments et identifiants de test

| Élément | data-testid |
|---|---|
| Bouton Se connecter avec GitHub | `login-github-button` |
| Message de compte refusé | `login-denied-message` |
| Champ du jeton GitHub, masqué | `login-token-input` |
| Bouton Se connecter du poste | `login-token-submit` |
| Message de jeton refusé ou sans droit | `login-token-error-message` |
| Message de GitHub injoignable | `login-github-unavailable-message` |
| Message d'aucun espace autorisé | `login-no-space-message` |
| Commande de déconnexion | `logout-button` |
| Message de session expirée | `login-session-expired-message` |
| Message de GitHub injoignable à une revérification, sur l'écran de l'action | `session-github-unavailable-message` |
