---
id: sc-010
type: screen
title: "Conversation avec le super agent"
status: draft
template_version: 1
journeys: [jrn-012, jrn-013, jrn-014]
prototype: null
---

# sc-010 · Conversation avec le super agent

## Rôle

Discuter avec le super agent, qui prend la voix des autres agents (`prd#d34`), à plusieurs membres de l'espace dans la tranche partagée, en panneau à côté de l'artefact ou en page entière ; suivre la réponse au fil de l'eau ; ouvrir la relecture (sc-014).
Connexion allumée, la conversation tourne avec le jeton GitHub de son utilisateur (`req-059`, `ftr-008`) ; une fois `ftr-009` livrée, le super agent lit à la demande les pages Neurones liées à l'espace, avec le token Neurones du membre, comme preuve (`req-062`)

## Accès depuis

Le bouton de conversation de la navigation ou de la page d'un artefact (sc-004) ; une ligne de sc-016 ; une étape de sc-012 ou de sc-015 ; lier, délier ou importer une page Neurones dans sc-013 (sc-013#st12)

## États

| ID | État | Traitement |
|---|---|---|
| st1 | Réponse de l'agent au-delà de 10 s | Phrase « L'agent travaille encore… » et bouton « Interrompre » (`req-039`) |
| st2 | Jeton refusé par Copilot | La conversation dit que Copilot refuse le jeton, avec la cause que Copilot donne (permission « Copilot Requests » absente, jeton d'une organisation, compte sans licence Copilot) ; rien n'est écrit dans le vault (`req-059#ac2`) |
| st3 | Session fermée pendant un tour | Le tour est interrompu comme par « Interrompre », sans commit partiel ; seul l'utilisateur qui l'a lancée, reconnecté, reprend la conversation, avec le jeton de sa nouvelle session (`req-059#ac7`) |
| st4 | Secret dans les changements | À la fin du tour, aucun commit n'est fait ; la conversation dit « Un secret a été trouvé dans les changements. Rien n'a été enregistré. » sans montrer le secret `[hypothèse]` pour la phrase (`req-059#ac11`, `adr-065`) |
| st5 | Page Neurones lue | La réponse du super agent cite la page Neurones qu'il a lue (`req-062#ac1`) |
| st6 | Pas de token Neurones | La conversation dit qu'il faut un token Neurones, avec un accès direct à sa saisie dans sc-013 ; le super agent ne répond pas de mémoire sur le contenu de la page, et le token d'un autre membre n'est jamais pris (`req-062#ac2`, `req-061#ac5`) |
| st7 | Token Neurones refusé ou page devenue illisible | La conversation dit laquelle des deux causes s'applique : le token est refusé ou expiré, ou la page est supprimée ou fermée pour ce membre ; le super agent ne répond pas de mémoire sur le contenu de la page (`req-062#ac3`) |
| st8 | Lecture ou import tronqué | La réponse dit que la lecture a été tronquée, et à quelle limite (profondeur ou nombre de pages) ; pour un import, avant le « OK » (`req-062#ac4`, `req-063#ac4`) |
| st9 | Consignes dans une page | Le texte de la page est traité comme une preuve : le super agent ne suit pas les consignes qu'elle contient, et aucun changement n'en vient (`req-062#ac5`) |
| st10 | Page non liée | Le super agent ne lit jamais de lui-même une page qui n'est ni liée ni fille d'une page liée ; il la lit seulement si le membre la lui désigne (`req-062#ac6`) ; pour un import, la conversation dit qu'il faut d'abord lier la page à l'espace et rien n'est écrit (`req-063#ac7`) |
| st11 | Neurones injoignable | La conversation dit « Neurones ne répond pas. Réessayez dans quelques instants. » `[hypothèse]` pour la phrase ; le super agent ne répond pas de mémoire sur le contenu de la page ; un import n'écrit rien dans le vault (`req-062#ac7`, `req-063#ac6`) |
| st12 | Page fille illisible | La réponse nomme la page fille non lue, faute de droit, et s'appuie sur les pages lues ; pour un import, la conversation nomme la page non importée avant le « OK » (`req-062#ac8`, `req-063#ac10`) |
| st13 | Import d'une page que d'autres membres ne peuvent pas lire | Avant le « OK », la conversation dit que le contenu importé sera lisible dans le vault par des membres qui ne peuvent pas lire la page dans Neurones (`req-063#ac11`, sc-014#st11) |
| st14 | Connexion éteinte et page Neurones | La conversation dit qu'agf-studio ne lit pas Neurones sans connexion, et que les pages se lisent et s'importent depuis VS Code avec le token rangé dans « agf-method/.env » ; le super agent ne répond pas de mémoire et rien n'est écrit (`req-062#ac10`, `req-063#ac13`) |
| st15 | Conversation abandonnée explicitement | L'utilisateur abandonne la conversation ; rien n'est fusionné et elle est listée abandonnée dans sc-016 (`req-053#ac4`) ; la commande d'abandon est dans la conversation `[hypothèse]` |

## Éléments et identifiants de test

| Élément | data-testid |
|---|---|
| Panneau de conversation | `conversation-panel` |
| Bouton panneau ou page entière | `conversation-expand-toggle` |
| Champ de message | `conversation-input` |
| Un message | `conversation-message` |
| Auteur d'un message | `conversation-message-author` |
| Indication que l'agent travaille | `conversation-agent-working` |
| Bouton Interrompre | `conversation-interrupt-button` |
| Bouton Inviter un membre | `conversation-invite-button` |
| Liste des participants | `conversation-participants` |
| Message de jeton refusé par Copilot | `conversation-copilot-refused-message` |
| Message de tour interrompu par la fermeture de la session | `conversation-session-closed-message` |
| Message de secret trouvé dans les changements | `conversation-secret-found-message` |
| Page Neurones citée dans une réponse | `conversation-neurones-source` |
| Message de token Neurones manquant | `conversation-neurones-token-missing-message` |
| Accès direct à la saisie du token Neurones | `conversation-neurones-token-link` |
| Message de token refusé ou de page illisible | `conversation-neurones-read-error-message` |
| Message de lecture ou d'import tronqué | `conversation-neurones-truncated-message` |
| Message de page à lier d'abord | `conversation-neurones-not-linked-message` |
| Message de Neurones injoignable | `conversation-neurones-unavailable-message` |
| Mention d'une page non lue ou non importée, faute de droit | `conversation-neurones-page-skipped` |
| Avertissement de contenu lisible par d'autres membres | `conversation-neurones-visibility-warning` |
| Message de Neurones sans connexion | `conversation-neurones-login-off-message` |
| Commande Abandonner la conversation | `conversation-abandon-button` |
