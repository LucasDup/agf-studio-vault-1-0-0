---
id: sc-010
type: screen
title: "Conversation avec le super agent"
status: draft
template_version: 2
journeys: [jrn-012, jrn-013, jrn-014]
prototype: null
---

# sc-010 · Conversation avec le super agent

## Rôle

La première version ftr-011 est locale et éphémère selon adr-081 : les descriptions partagées, authentifiées et persistantes ci-dessous restent la cible ultérieure, pas des fonctions activées par ce mode.

Discuter avec le super agent, qui prend la voix des autres agents (`prd#d34`), à plusieurs membres de l'espace dans la tranche partagée ; dans la cible, le panneau de conversation occupe le panneau droit de sc-017 et peut récupérer l'espace du panneau artefact masqué ; suivre la réponse au fil de l'eau et ouvrir la relecture sc-014 (`experience#d21`).
Connexion allumée, la conversation tourne avec le jeton GitHub de son utilisateur (`req-059`, `ftr-008`) ; une fois `ftr-009` livrée, le super agent lit à la demande les pages Neurones liées à l'espace, avec le token Neurones du membre, comme preuve (`req-062`) ; joindre un fichier ou une archive ZIP, déposé dans `inbox/` du worktree de la conversation et qui n'entre dans la branche principale que par « OK » (`req-067`, `adr-072`)

## Accès depuis

Le bouton de conversation de la navigation ou de la page d'un artefact (sc-004) ; une ligne de sc-016 ; une étape de sc-012 ou de sc-015 ; lier, délier ou importer une page Neurones dans sc-013 (sc-013#st12)
Quand le panneau de conversation est masqué, l'accès en bas à droite de sc-017 restaure la conversation en cours (`experience#d21`).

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
| st16 | Fichier joint | Le fichier joint apparaît dans la conversation ; l'agent écrit son résumé avec `agf-inbox` dans le worktree avant le « OK », et les changements proposés montrent « inbox/<nom> » et son résumé « inbox/<nom>.md », relus ensemble ; ils n'entrent dans la branche principale qu'au « OK » (`req-067#ac1`, `req-067#ac18`, `adr-073`) |
| st17 | Format refusé | La conversation dit que ce format n'est pas admis et donne les formats admis ; aucun changement n'est proposé (`req-067#ac2`) |
| st18 | Fichier trop grand | La conversation dit que le fichier dépasse 20 Mo `[hypothèse]` pour la borne ; rien n'est proposé pour lui (`req-067#ac3`) |
| st19 | Document de même nom dans l'inbox | Avant le « OK », la conversation dit que le document « inbox/<nom> » sera remplacé, l'ancien restant dans l'historique git (`req-067#ac4`) |
| st20 | Fichier joint puis conversation abandonnée | Rien de ce qui a été joint n'entre dans la branche principale (`req-067#ac5`, sc-010#st15) |
| st21 | Secret dans un fichier joint | Comme st4 : aucun commit, la conversation dit qu'un secret a été trouvé, sans le montrer ; vaut aussi pour un fichier décompressé d'une archive (`req-067#ac6`, `req-067#ac12`, `adr-070`) |
| st22 | Archive ZIP décompressée | Les changements proposés montrent les fichiers de l'archive sous « inbox/<nom de l'archive>/ », avec leur arborescence, et jamais l'archive elle-même ; une archive dans l'archive reste un fichier (`req-067#ac7`, `req-067#ac11`) |
| st23 | Archive trop grande ou trop nombreuse | La conversation dit que l'archive dépasse 100 Mo une fois décompressée ou 500 fichiers `[hypothèse]` pour les bornes ; aucun de ses fichiers n'est proposé (`req-067#ac8`) |
| st24 | Archive avec un chemin hors de son dossier | La conversation dit qu'un chemin sort du dossier de l'archive (« ../ », chemin absolu, lien symbolique) ; toute l'archive est refusée et rien n'est écrit dans le worktree (`req-067#ac9`) |
| st25 | Archive chiffrée ou illisible | La conversation dit que l'archive est chiffrée, ou qu'elle ne se lit pas ; aucun de ses fichiers n'est proposé (`req-067#ac10`) |
| st26 | Nom de fichier non admis | La conversation dit que le nom du fichier n'est pas admis (« / », « \ », « .. », caractère de contrôle ou point initial) ; rien n'est écrit dans le worktree (`req-067#ac13`) |
| st27 | Fichier sauté dans une archive | Les autres fichiers de l'archive sont proposés ; la conversation nomme chaque fichier sauté parce que son format n'est pas admis (`req-067#ac14`) |
| st28 | Dossier de l'archive déjà présent | Les fichiers de l'archive sont proposés sous « inbox/<nom de l'archive>-2/ », et la conversation le dit ; l'ancien dossier ne change pas (`req-067#ac15`) |
| st29 | Deux fichiers joints de même nom | La conversation dit que le premier fichier joint est remplacé par le second ; un seul « inbox/<nom> » est proposé (`req-067#ac16`) |
| st30 | Fichier joint retiré avant « OK » | Le membre retire un fichier joint ; le fichier et son résumé disparaissent des changements proposés, les autres restent (`req-067#ac17`) |
| st31 | Secret dans un document bureautique | Comme st21, pour un secret trouvé dans le texte extrait d'un `.docx`, `.xlsx`, `.pptx` ou `.pdf` ; le fichier n'est pas proposé (`req-067#ac19`, `adr-073`) |
| st32 | Panneau de conversation masqué puis restauré | Conversation, position de lecture et brouillon sont conservés ; masquer ne déclenche ni abandon ni interruption (`experience#d21`) |
| st33 | Artefact consulté différent du sujet de travail | Le repère de contexte du panneau de conversation continue de désigner son sujet de travail ; la consultation d'un autre onglet ne le change pas. Le repère permet de revenir à l'artefact de travail (`experience#d21`). |
| st34 | Lien d'artefact dans un message | Un clic ouvre ou sélectionne l'onglet de l'artefact au centre, en rouvrant le panneau si nécessaire ; l'onglet n'est pas dupliqué (`experience#d19`) |
| st35 | Tour ayant modifié des fichiers | La fin du tour donne accès au diff indexé avant commit. Après approbation explicite seulement, le résumé expose le SHA approuvé et sa consultation ; la fin du workflow est distincte (adr-082). |
| st36 | Conversation locale éphémère | Avant le premier envoi, annoncer que le redémarrage du serveur efface les conversations mais conserve fichiers et commits ; aucun indicateur de sauvegarde durable du conversation. |
| st37 | Serveur local redémarré | Ancienne conversation indisponible ; ne pas récupérer, réenvoyer ni rattacher ses fichiers à une nouvelle conversation. Proposer une nouvelle conversation ; anciennes données de conversation invalidées. |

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
| Masquer le panneau de conversation (proposé) | `conversation-hide-button` |
| Contexte de travail du panneau de conversation (proposé) | `conversation-work-context` |
| Revenir à l'artefact de travail (proposé) | `conversation-work-context-link` |
| Changer explicitement le contexte de travail (proposé) | `conversation-work-context-change` |
| Lien d'artefact dans un message (proposé) | `conversation-artifact-link` |
| Résumé d'un changement committé (proposé) | `conversation-change-summary` |
| Lien vers le diff du commit (proposé) | `conversation-change-diff-link` |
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
| Bouton Joindre un fichier | `conversation-attach-button` |
| Un fichier joint dans la conversation | `conversation-attachment` |
| Message de fichier refusé (format, taille) | `conversation-attachment-refused-message` |
| Avertissement de document de même nom remplacé | `conversation-attachment-replace-warning` |
| Message d'archive refusée (taille, nombre de fichiers, chemin, chiffrée ou illisible) | `conversation-archive-refused-message` |
| Mention d'un fichier sauté dans une archive | `conversation-archive-skipped-entry` |
| Mention du dossier de l'archive renommé | `conversation-archive-renamed-notice` |
| Bouton Retirer un fichier joint | `conversation-attachment-remove-button` |
| Avis de durée de conversation locale (proposé) | `conversation-memory-notice` |
| Message de serveur redémarré (proposé) | `conversation-runtime-changed` |
| Ouvrir une nouvelle conversation locale (proposé) | `conversation-new-local` |

## Interactions

En mode local éphémère uniquement, la découverte local-spaces fournit le runtimeId. Son changement efface l’état client des anciennes conversations et leurs brouillons, sans toucher les onglets de lecture du vault. Le message distingue perte des conversations et conservation des fichiers/Git. Masquer, restaurer ou reconnecter dans le même processus garde la conversation ; redémarrer ne la garde pas. Pas d’écran de récupération ou de rétention ajouté.

Travailler sur cet artefact change explicitement le contexte, null affichant Espace entier ; la confirmation de req-080 garde le brouillon de A et attend le CAS avant de montrer B. Un tour en cours interdit ce changement. Une invitation ouvre d’abord la question puis propose un brouillon à envoyer explicitement. Les références et les cibles qN proviennent des entrées validées, avec source worktree visible. Le cumul de toutes les questions et modifications reste dans la même conversation ; un seul contexte actif, aucune sélection multi-artefacts.

Le sujet de travail et l'artefact consulté sont distincts ; ouvrir un lien ne change pas le contexte du panneau de conversation (`experience#d21`).
Dans ftr-011, « Travailler sur cet artefact » demande explicitement le changement ; le repère désigne l'artefact ou « Espace entier ». Un brouillon est conservé par conversation et contexte. Si A contient un brouillon non vide, une confirmation explique qu'il reste avec A : Annuler conserve A et son brouillon ; Confirmer sélectionne B avec son propre brouillon. Changer de contexte ne change jamais le cumul Git de la conversation ni les questions de A.
La fermeture du panneau est un masquage ; les commandes « Interrompre » et « Abandonner » gardent leurs effets propres.
La réouverture utilise le bouton fixe en bas à droite « Ouvrir la conversation », sans notification ni ouverture automatique ; sans conversation existante il ouvre la surface de démarrage sans envoyer de message. Cette fonction est hors ftr-012.
Un tour modificateur ne crée aucun commit automatique. « Relire les changements » prépare le diff indexé dans sc-014 ; « Valider et enregistrer le commit » approuve son seul instantané. D’autres tours peuvent continuer dans la même branche, initialement feat/test. « Terminer et publier » déclenche séparément synchronisation main, fusion et push ; aucun succès avant preuve distante. Aucun SHA n’est annoncé avant approbation réussie, ni pour un échange sans modification.
Le lien de changement ouvre la relecture Git de sc-014 ; le lien d'artefact ouvre sa lecture normale dans sc-004. Dans les deux cas, le contexte de travail reste stable.

## Décisions

- **d1** · 2026-10-22 · La conversation permet de joindre un fichier ou une archive ZIP, déposé dans inbox/ du worktree jusqu'au « OK » : sc-010#st16 à st25 et cinq identifiants de test disent le fichier joint, ses refus (format, taille, archive trop grande, chemin hors du dossier, archive chiffrée ou illisible), le document de même nom, l'abandon et le secret.
  - Raison : ftr-004#d25 et réponse du product owner d'agf-studio du 2026-10-22 sur les archives ZIP ; req-067, adr-072. Les bornes et les phrases restent des [hypothèse].
  - Décidé par : UX designer (agf-ux, séance du product owner d'agf-studio)
- **d2** · 2026-10-29 · [déclaré] Travailler sur cet artefact change explicitement le contexte ; sans artefact le contexte est Espace entier. Les brouillons sont propres à conversation+contexte. Un brouillon non vide exige confirmation : annuler préserve A ; confirmer conserve son brouillon et ouvre B avec le sien. Aucun changement de contexte ne modifie la portée cumulative Git ni les questions. Le contexte multi-artefacts est exclu.
  - Raison : Mission 01 ; req-080 empêche de diriger vers B une demande préparée pour A.
  - Décidé par : UX et produit, délégation du product owner
- **d3** · 2026-10-29 · Travailler sur cet artefact change explicitement le contexte, null affichant Espace entier ; la confirmation de req-080 garde le brouillon de A et attend le CAS avant de montrer B. Un tour en cours interdit ce changement. Une invitation ouvre d’abord la question puis propose un brouillon à envoyer explicitement. Les références et les cibles qN proviennent des entrées validées, avec source worktree visible. Le cumul de toutes les questions et modifications reste dans la même conversation ; un seul contexte actif, aucune sélection multi-artefacts.
  - Raison : Choix UX de composition et contrat adr-077.
  - Décidé par : UX designer
- **d4** · 2026-10-29 · Phase locale mission 44 : avis de durée avant envoi et état de serveur redémarré, st36/st37, avec identifiants proposés conversation-memory-notice, conversation-runtime-changed et conversation-new-local. Les états authentifiés/partagés restent la cible ultérieure ; aucune connexion ni reprise persistante activée. Un redémarrage ne doit jamais réenvoyer le brouillon.
  - Raison : Choix utilisateur sans base ; préserver les fichiers/Git sans présenter leur présence comme une conversation récupérable.
  - Décidé par : UX designer, auteur mission 44
- **d5** · 2026-10-29 · Mission47 : aucun SHA ou commit annoncé à la simple fin d’un tour. La conversation propose de relire l’index puis d’approuver son commit exact ; les tours suivants restent sur la branche. Terminer et publier est séparé, avec état réel de synchronisation/fusion/push. La perte des conversations au redémarrage et la conservation Git restent explicites.
  - Raison : But utilisateur prioritaire, sans faux statut de publication ni modification de contexte implicite.
  - Décidé par : UX designer, auteur mission47

## Questions ouvertes
