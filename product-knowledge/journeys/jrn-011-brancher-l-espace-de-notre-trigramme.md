---
id: jrn-011
type: journey
title: "Brancher l'espace de notre trigramme"
status: draft
template_version: 4
capabilities: [cap-acces, cap-administration]
---

# jrn-011 · Brancher l'espace de notre trigramme

## Protagoniste et contexte

L'utilisateur de l'espace d'un trigramme, le jour où son équipe passe à agf-studio : il a l'habilitation agf-studio du trigramme et les droits Maintainer sur le vault et les repositories de code dans GitLab `[déclaré]` (product owner d'agf-studio, 2026-10-20 ; `prd#d25`, `prd#d28`).
Il veut brancher l'espace vite, puis laisser son équipe le mettre en route `[déclaré]` (`cap-administration#d5`).
L'utilisateur de l'espace fait les connexions ; ici, il les fait avec ses droits dans GitLab `[déclaré]` (`ftr-004#d17`).
Dans la tranche locale, il se connecte en collant un jeton GitHub fine-grained de son compte, et l'espace est celui du trigramme démo, dont la configuration du poste donne la liste des comptes autorisés `[déclaré]` (`prd#d41`, `adr-005`, `adr-025`).

## Objectif

Au départ, l'espace du trigramme n'est pas branché.
À la fin, l'espace est relié au vault et aux seuls repositories de code choisis, avec deux jetons GitLab acceptés, et l'équipe sait qu'elle peut commencer.

## Étapes

| Étape | Action de l'utilisateur | Résultat visible | Requirements | Origine |
|---|---|---|---|---|
| s1 | Se connecte avec son compte GitHub d'entreprise | Sur le poste, l'écran où il colle son jeton GitHub, puis l'espace du trigramme démo ; sur le serveur, le SSO de l'entreprise, puis la liste des espaces auxquels il a accès | req-058#ac1, req-042, cap-acces | [document] req-058, req-042 |
| s2 | Ouvre l'espace de son trigramme | Son guide de premier usage s'ouvre sur la première étape non faite, celle des connexions | req-046#ac1 | [document] req-046 |
| s3 | Génère dans GitLab un jeton en lecture et écriture sur le vault et un jeton en lecture seule sur les repositories de code | Les deux jetons et leur date d'expiration, dans GitLab | hors produit | [déclaré] prd#d25, contexte de la journey |
| s4 | Saisit les deux jetons dans l'écran d'administration de l'espace | Les jetons sont acceptés après contrôle, dont celui que le jeton des repositories de code est bien en lecture seule ; ils ne sont plus jamais réaffichés | req-043#ac1, req-045#ac1 | [document] req-043, req-045 |
| s5 | Choisit les repositories de code à lier, en lisant le rôle de chacun | **Le vault et les repositories choisis sont reliés à l'espace** | req-044 | [document] req-044 |
| s6 | Copie le message prêt à envoyer que propose agf-studio et le poste dans le canal de son équipe | Un message avec le lien de l'espace, qui invite l'équipe à suivre le setup guidé (`jrn-011#d1`) | cap-administration | [document] jrn-011#d1 |

## Moment clé

À l'étape s5, l'espace voit enfin le vault et le code du produit : l'utilisateur de l'espace n'a plus rien à configurer sur les postes, et l'équipe peut travailler.

## Variantes et échecs

- **s1 · Jeton GitHub refusé, classique ou GitHub injoignable** : la connexion est refusée avec la cause, et aucun espace n'est montré ; l'utilisateur de l'espace colle un autre jeton ou réessaie. Requirements : req-058#ac2, req-058#ac3, req-058#ac4.
- **s4 · Jeton des repositories de code avec un droit d'écriture** : agf-studio le refuse, dit qu'il doit être en lecture seule et demande un autre jeton ; rien n'est enregistré. Requirements : req-043#ac2, req-043#ac6.
- **s4 · Jeton du vault sans droit d'écriture, ou qui n'ouvre pas le repository du vault** : agf-studio le refuse, en nommant le repository du vault quand c'est lui qui manque ; rien n'est enregistré. Requirements : req-043#ac4, req-043#ac5.
- **s4 · Jeton refusé par GitLab (expiré, droits insuffisants, mauvais repository)** : agf-studio dit lequel des deux jetons est refusé et pourquoi ; l'utilisateur de l'espace en génère un autre. Requirements : req-043#ac3.
- **s5 · Aucun repository de code lié** : l'espace ne relie que le vault ; l'étape des repositories liés reste à faire, et le guide continue sur les autres étapes. Requirements : cap-administration, req-046#ac6.
- **s2 à s5 · Abandon en cours de route** : ce qui est fait est gardé, puisque l'état de chaque étape se calcule sur l'état de l'espace ; à la prochaine ouverture, son guide s'ouvre sur la première étape non faite. Requirements : req-046#ac2, req-046#ac6.
- **s2 · Connexions déjà faites par un autre membre** : l'étape est montrée faite et le guide ouvre la première étape non faite. Requirements : req-046#ac2.

## Questions ouvertes

## Décisions

- **d1** · 2026-10-20 · Le passage de relais à l'équipe se fait par un message prêt à copier, avec le lien de l'espace, que le tech lead poste dans le canal de son équipe ; agf-studio n'envoie pas de notification.
  - Raison : Recommandation de l'UX confirmée par le product owner d'agf-studio [déclaré] (2026-10-20) : agf-studio ne tient pas de liste d'utilisateurs (prd#d28), une notification demanderait une intégration de plus pour le MVP.
  - Alternatives écartées : Une notification envoyée par agf-studio aux membres du groupe de l'annuaire : écartée pour le MVP.
  - Décidé par : product owner d'agf-studio
