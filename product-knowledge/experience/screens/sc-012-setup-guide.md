---
id: sc-012
type: screen
title: "Setup guidé"
status: draft
template_version: 2
journeys: [jrn-011, jrn-012]
prototype: null
---

# sc-012 · Setup guidé

## Rôle

Suivre son guide de premier usage, propre à chaque membre de l'espace : les quatre étapes (connexions, repositories liés, inbox, démarrage de la connaissance produit ; l'étape configuration est retirée, `ftr-004#d25`), que l'utilisateur de l'espace fait dans l'ordre qu'il veut et qui lui font découvrir les fonctionnalités une à une ; chaque membre peut sauter son guide pour lui seul et le reprendre depuis la navigation (`req-046`, `ftr-004#d15`, `ftr-004#d17`).
L'état de chaque étape se calcule à la lecture, sur l'état actuel de l'espace, et une étape redevient à faire quand sa cause disparaît ; quand toutes sont faites, la progression (sc-015) prend la place du guide (`ftr-004#d16`).
L'étape « lier un espace Neurones » n'apparaît qu'une fois `ftr-009` livrée (`ftr-004#d15`) ; le guide est de la tranche locale, sur le profil local, connexion allumée ou éteinte (`ftr-004#d21`, `adr-025`) ; l'étape des repositories liés fait cloner par le back end, en lecture seule, un repository déclaré (`req-066`, `adr-023`, `architecture#d89`), dans les clones de l'espace seul (`code/<trigramme>/<repository>/`, `adr-022`), l'étape inbox passe par un fichier joint à une conversation (`req-067`, sc-010).

## Accès depuis

L'ouverture de l'espace, tant qu'une étape est à faire et que le membre n'a pas sauté son guide ; la commande de reprise du guide dans la navigation (`req-046#ac4`) ; la progression (sc-015)

## États

| ID | État | Traitement |
|---|---|---|
| st1 | Setup sauté | Remplacé par st8 : le saut vaut pour le membre seul (`ftr-004#d15`). Ancien traitement : l'espace s'ouvre sur sc-002 ; la progression reste visible et le setup peut reprendre (`jrn-012`) |
| st2 | Connexions pas faites | Remplacé par st6 : l'utilisateur de l'espace fait chaque étape, dans l'ordre qu'il veut (`ftr-004#d17`). Ancien traitement : l'étape des connexions est proposée à l'utilisateur de l'espace en premier, les autres suivent dans l'ordre |
| st3 | Étape faite par un autre membre | L'étape est montrée faite dans le guide de chaque membre tant que sa cause tient, et le guide ouvre la première étape non faite (`req-046#ac2`, `ftr-004#d16`) |
| st4 | Aucun document à déposer | Remplacé par st7 : l'étape inbox n'est faite qu'avec un document déposé (`ftr-004#d16`). Ancien traitement : l'étape inbox passe, comme faite (`ftr-004#d2`) |
| st5 | Setup sauté en cours de route | Remplacé par st8 : le saut vaut pour le membre seul (`ftr-004#d15`). Ancien traitement : l'espace s'ouvre sans le tutoriel et les étapes déjà faites restent faites (`req-046#ac3`) |
| st6 | Guide d'un membre, connexions non faites | Remplacé par st14 : le guide a quatre étapes, sans l'étape configuration (`ftr-004#d25`). Ancien traitement : les cinq étapes sont montrées, la première non faite ouverte ; l'utilisateur de l'espace fait l'étape des connexions comme n'importe quelle autre, dans sc-013 (`req-046#ac1`, `ftr-004#d17`) |
| st7 | Aucun document dans l'inbox | L'étape inbox reste à faire tant qu'aucun document n'y est déposé ; le membre peut faire une autre étape, et le démarrage de la connaissance produit part alors d'une simple description (`ftr-004#d16`, `ftr-004#d17`, `jrn-012`) |
| st8 | Guide sauté par un membre | L'espace s'ouvre pour lui sans le guide ; le guide des autres membres ne change pas ; les étapes déjà faites restent faites (`req-046#ac3`, `ftr-004#d15`) |
| st9 | Guide repris depuis la navigation | Le membre choisit la reprise du guide dans la navigation ; son guide s'ouvre sur la première étape non faite (`req-046#ac4`) |
| st10 | Étape redevenue à faire | Quand sa cause disparaît (jeton du vault expiré, repository délié), l'étape est montrée à faire dans le guide de chaque membre (`req-046#ac5`, `ftr-004#d16`) |
| st11 | Étape faite hors de l'ordre | L'étape faite est montrée faite, et le guide ouvre la première étape non faite de la liste, même placée avant elle (`req-046#ac6`, `ftr-004#d17`) |
| st12 | Toutes les étapes faites | Le guide ne s'affiche plus ; la progression de l'espace (sc-015) s'affiche à sa place (`req-046#ac7`, `ftr-004#d16`) |
| st13 | Guide indisponible | Quand le vault ou l'espace ne se lit pas ou dépasse le délai, message d'état « Le guide est indisponible pour le moment. Réessayez dans quelques instants. » `[hypothèse]` pour la phrase ; aucune étape n'est montrée à faire (`sty-043#c1`, `ftr-004#d19`) |
| st14 | Guide d'un membre, quatre étapes | Les quatre étapes, connexions, repositories liés, inbox et démarrage, sont montrées, la première non faite ouverte ; l'utilisateur de l'espace fait l'étape des connexions comme n'importe quelle autre (`req-046#ac1`, `ftr-004#d25`) |
| st15 | Repositories déclarés à lier | L'étape liste les repositories que le vault déclare, chacun avec son rôle et un bouton « Lier » ; un repository cloné et à jour est montré lié, avec un bouton « Délier » (`req-066#ac1`, `req-066#ac2`) |
| st16 | Clone en cours | Pendant le clone, la ligne du repository dit « Clonage en cours… » `[hypothèse]` pour la phrase ; l'étape reste à faire tant que le clone n'est pas fini (`req-066#ac1`) |
| st17 | Pas de jeton du code | Message d'état « Il manque le jeton du code pour cloner ce repository. » `[hypothèse]` pour la phrase, avec un accès à l'étape des connexions ; rien n'est cloné (`req-066#ac5`) |
| st18 | Jeton du code refusé | Message d'état « GitLab refuse le jeton du code pour ce repository. » `[hypothèse]` pour la phrase ; aucun clone, même partiel (`req-066#ac6`) |
| st19 | Repository injoignable | Message d'état qui nomme le repository qui ne répond pas, sans dire que le jeton est refusé ; aucun clone, même partiel (`req-066#ac7`) |
| st20 | Repository non déclaré | Message d'état qui dit que le vault ne déclare pas ce repository ; rien n'est cloné (`req-066#ac8`) |
| st21 | Clone en retard | Remplacé par st25 : un clone en retard est avancé à la relecture (`req-066#ac3`, `adr-023`). Ancien traitement : le repository dont le remote a une révision plus récente que son clone n'est plus montré lié, et la ligne le dit ; l'étape redevient à faire s'il était le seul (`req-066#ac3`, `req-046#ac10`) |
| st22 | Repository délié | Le clone de cet espace est supprimé par le back end, jamais celui d'un autre espace qui lie le même repository ; il n'est plus montré lié, et l'étape redevient à faire s'il était le seul (`req-066#ac4`, `req-046#ac10`) |
| st23 | Étape changée sur un autre poste | Là où le remote du vault se lit avec le jeton du vault, une étape qu'une fusion faite sur un autre poste rend faite ou à faire change dans le guide dans les 60 s qui suivent la fusion, sans action du membre (`req-046#ac2`, `adr-023`) |
| st24 | Jeton à saisir de nouveau | Connexion allumée, un jeton GitLab qui ne se déchiffre plus, absent ou dont la date d'expiration est passée laisse l'étape des connexions à faire (`req-046#ac9`) |
| st25 | Clone avancé à la relecture | À chaque relecture du remote, au moins toutes les 30 s, le clone d'un repository lié est avancé à la dernière révision de sa branche déclarée ; il reste montré lié (`req-066#ac3`, `adr-023`) |
| st26 | Clone interrompu repris | Après un arrêt du back end pendant un clone, la ligne dit de nouveau « Clonage en cours… » ; le clone partiel est supprimé et refait, et le repository n'est montré lié qu'une fois son clone complet (`req-066#ac10`) |
| st27 | Relecture du repository en échec | La ligne du repository lié dit que GitLab refuse le jeton du code, ou que le repository ne répond pas ; le clone est gardé à sa dernière révision et l'étape ne change pas d'état (`req-066#ac11`) |
| st28 | Repository que le vault ne déclare plus | Il n'est plus listé ni montré lié, et son clone est supprimé par le back end ; l'étape redevient à faire s'il était le seul (`req-066#ac12`) |
| st29 | Branche déclarée absente | Message d'état qui nomme la branche déclarée absente du remote du repository ; aucun clone, même partiel (`req-066#ac13`) |
| st30 | Deux « Lier » en même temps | Un seul clone est fait ; le repository est montré lié pour les deux membres, sans message d'erreur (`req-066#ac14`) |
| st31 | Vault sans jeton du vault | Connexion éteinte sans jeton du vault, l'étape des connexions est à faire et dit qu'il faut le jeton du vault ; les credentials git du poste ne comptent pas, seul le jeton du vault ouvre le remote, donné par la configuration du poste ou saisi par l'utilisateur de l'espace sur la plateforme partagée (`req-046#ac11`, `ftr-004#d29`, `adr-025`) |
| st32 | Jeton révoqué connexion éteinte | À une lecture du guide plus de 15 minutes après la dernière vérification `[hypothèse]`, les jetons de la configuration du poste sont vérifiés de nouveau ; un jeton refusé rend l'étape des connexions à faire et la dit refusée (`req-046#ac5`) |
| st33 | Branches principales d'un repository lié | La ligne d'un repository lié liste ses branches principales, telles que les documents d'architecture les présentent, et rien d'autre (ni dernier commit, ni autre information) ; la liste vient d'une évolution d'agf-method pas encore disponible et se lit dans le clone du repository `[hypothèse]` ; tant qu'elle n'est pas livrée, la ligne n'en montre aucune et n'en dit rien (`ftr-004#d30`, `req-066`) |
| st34 | Back end saturé | Quand le limiteur des lancements de la commande refuse la demande, le message d'état « Le serveur est occupé. Réessayez dans quelques instants. » `[hypothèse]` pour la phrase s'affiche ; rien n'est changé, et la nouvelle tentative attend au moins la durée donnée par `Retry-After` (`adr-015`, `contracts/space-code-repositories.yaml`) |

## Éléments et identifiants de test

| Élément | data-testid |
|---|---|
| Liste des étapes du setup | `setup-steps` |
| Une étape du setup | `setup-step` |
| Bouton Passer le setup | `setup-skip-button` |
| Marque « faite » d'une étape | `setup-step-done` |
| Étape à laquelle le setup reprend | `setup-step-current` |
| Commande de reprise du guide, dans la navigation | `setup-resume-button` |
| Marque « à faire » d'une étape | `setup-step-todo` |
| Message de guide indisponible | `setup-unavailable-message` |
| Liste des repositories déclarés de l'étape | `setup-repository-list` |
| Un repository déclaré | `setup-repository-item` |
| Bouton Lier un repository | `setup-repository-link-button` |
| Bouton Délier un repository | `setup-repository-unlink-button` |
| Marque « lié » d'un repository | `setup-repository-linked` |
| Mention de clone en cours | `setup-repository-cloning` |
| Mention de clone en retard | `setup-repository-outdated` |
| Message d'échec du clone | `setup-repository-error-message` |
| Branches principales d'un repository lié | `setup-repository-main-branches` |
| Message de back end occupé | `setup-repository-busy-message` |
| Message d'échec de la relecture d'un repository lié | `setup-repository-reread-error` |
| Message d'un jeton refusé à l'étape des connexions | `setup-connections-error-message` |

## Questions ouvertes

## Décisions

- **d1** · 2026-10-22 · Quand toutes les étapes sont faites, le guide ne s'affiche plus et la progression prend sa place (sc-012#st12) ; quand le vault ou l'espace ne se lit pas, le guide dit qu'il est indisponible et ne montre aucune étape à faire (sc-012#st13).
  - Raison : ftr-004#d16 (quand toutes les étapes sont faites, le guide laisse la place à la progression ; req-046#ac7) et ftr-004#d19 (la progression indisponible, jamais « à faire »), réponses du product owner d'agf-studio du 2026-10-22 ; sty-043#c1 et le 503 du contrat space-setup portent la même règle pour le guide. La phrase du message reste une [hypothèse].
  - Décidé par : UX designer (agf-ux, séance du product owner d'agf-studio)
- **d2** · 2026-10-22 · Le guide devient propre à chaque membre : sc-012#st1, st2, st4 et st5 restent à leur place, marqués « remplacé par », et les états st6 à st12 disent le guide de req-046 (tout membre fait chaque étape dans l'ordre qu'il veut, l'étape inbox n'est faite qu'avec un document, le saut vaut pour le membre seul et se reprend depuis la navigation, une étape redevient à faire, la progression prend la place du guide).
  - Raison : ftr-004#d15, ftr-004#d16 et ftr-004#d17 (product owner d'agf-studio, 2026-10-22) ; req-046#ac1 à req-046#ac7. Les stories sty-043 à sty-045 citent st1 à st5 : aucun état n'est renuméroté ni renommé.
  - Alternatives écartées : Réécrire st1 à st5 sur place : écarté, des stories les citent.
  - Décidé par : UX designer (agf-ux, séance du product owner d'agf-studio)
- **d3** · 2026-10-22 · Le guide a quatre étapes, sans l'étape configuration : sc-012#st6 reste à sa place, marqué « remplacé par st14 » ; st15 à st22 disent l'étape des repositories liés qui clone sur le poste un repository déclaré et ses échecs, st23 la fusion d'un autre poste vue dans les 60 s, st24 les jetons à saisir de nouveau ; le Rôle range le guide dans la tranche locale (ftr-004#d21, adr-025).
  - Raison : ftr-004#d25, réponses du product owner d'agf-studio du 2026-10-22 ; req-046, req-066, adr-023, adr-025. Aucun état n'est renuméroté : des stories citent st1 à st13.
  - Décidé par : UX designer (agf-ux, séance du product owner d'agf-studio)
- **d4** · 2026-11-01 · sc-012 aligné : l étape des repositories liés fait cloner par le back end dans les clones de l espace ; st33 liste les branches principales d un repository lié (data-testid setup-repository-main-branches, [hypothèse] tant que l évolution d agf-method n est pas livrée) ; st34 dit le back end occupé (503 avec Retry-After, adr-015) ; st31 dit que le jeton du vault peut être saisi par le tech lead sur la plateforme partagée.
  - Raison : ftr-004#d29, ftr-004#d30, architecture#d89, architecture#d92 (brief 81).
  - Décidé par : business analyst (brief 81, coordinateur)
