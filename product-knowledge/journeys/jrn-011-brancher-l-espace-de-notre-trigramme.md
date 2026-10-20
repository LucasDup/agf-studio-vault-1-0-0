---
id: jrn-011
type: journey
title: "Brancher l'espace de notre trigramme"
status: draft
template_version: 3
capabilities: [cap-acces, cap-administration]
---

# jrn-011 · Brancher l'espace de notre trigramme

## Protagoniste et contexte

Le tech lead d'un trigramme, le jour où son équipe passe à agf-studio : il a l'habilitation agf-studio du trigramme et les droits Maintainer sur le vault et les repositories de code dans GitLab `[déclaré]` (product owner d'agf-studio, 2026-10-20 ; `prd#d25`, `prd#d28`).
Il veut brancher l'espace vite, puis laisser son équipe le mettre en route `[déclaré]` (`cap-administration#d5`).

## Objectif

Au départ, l'espace du trigramme n'est pas branché.
À la fin, l'espace est relié au vault et aux seuls repositories de code choisis, avec deux jetons GitLab acceptés, et l'équipe sait qu'elle peut commencer.

## Étapes

| Étape | Action de l'utilisateur | Résultat visible | Requirements |
|---|---|---|---|
| s1 | Se connecte avec son compte GitHub d'entreprise | Le SSO de l'entreprise, puis la liste des espaces auxquels il a accès | cap-acces |
| s2 | Ouvre l'espace de son trigramme | Le setup guidé démarre à l'étape des connexions, avec la progression de l'espace | cap-administration |
| s3 | Génère dans GitLab un jeton en lecture et écriture sur le vault et un jeton en lecture seule sur les repositories de code | Les deux jetons et leur date d'expiration, dans GitLab | hors produit |
| s4 | Saisit les deux jetons dans l'écran d'administration de l'espace | Les jetons sont acceptés après contrôle, dont celui que le jeton des repositories de code est bien en lecture seule ; ils ne sont plus jamais réaffichés | cap-administration |
| s5 | Choisit les repositories de code à lier, en lisant le rôle de chacun | **Le vault et les repositories choisis sont reliés à l'espace** | cap-administration |
| s6 | Copie le message prêt à envoyer que propose agf-studio et le poste dans le canal de son équipe | Un message avec le lien de l'espace, qui invite l'équipe à suivre le setup guidé (`jrn-011#d1`) | cap-administration |

## Moment clé

À l'étape s5, l'espace voit enfin le vault et le code du produit : le tech lead n'a plus rien à configurer sur les postes, et l'équipe peut travailler.

## Variantes et échecs

- **s4 · Jeton des repositories de code avec un droit d'écriture** : agf-studio le refuse, dit qu'il doit être en lecture seule et demande un autre jeton ; rien n'est enregistré. Requirements : cap-administration.
- **s4 · Jeton refusé par GitLab (expiré, droits insuffisants, mauvais repository)** : agf-studio dit lequel des deux jetons est refusé et pourquoi ; le tech lead en génère un autre. Requirements : cap-administration.
- **s5 · Aucun repository de code lié** : l'espace ne relie que le vault ; le setup continue. Requirements : cap-administration.
- **s2 à s5 · Abandon en cours de route** : ce qui est fait est gardé, et le setup reprend à l'étape suivante à la prochaine ouverture `[hypothèse]`. Requirements : cap-administration.

## Questions ouvertes

## Décisions

- **d1** · 2026-10-20 · Le passage de relais à l'équipe se fait par un message prêt à copier, avec le lien de l'espace, que le tech lead poste dans le canal de son équipe ; agf-studio n'envoie pas de notification.
  - Raison : Recommandation de l'UX confirmée par le product owner d'agf-studio [déclaré] (2026-10-20) : agf-studio ne tient pas de liste d'utilisateurs (prd#d28), une notification demanderait une intégration de plus pour le MVP.
  - Alternatives écartées : Une notification envoyée par agf-studio aux membres du groupe de l'annuaire : écartée pour le MVP.
  - Décidé par : product owner d'agf-studio
