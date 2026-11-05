---
digest_of: revue-premier-usage-po-agf-studio-2026-10-31.md
source_sha256: 876027b755e4c03ea295a6e4073cb9867348351c1375215d17c1ec4f144f278a
digested: 2026-11-05
---
# Premier usage d'agf-studio par un product owner novice

## Source

`inbox/revue-premier-usage-po-agf-studio-2026-10-31.md`, note Markdown déposée le 2026-10-31 ; digérée le 2026-11-05.
Elle rapporte un parcours de l'application réelle (pas de la maquette) : back end `agf-studio-back` (jar du 2026-10-31, profil `local`), front `agf-studio-front` (`main`, commit `65ea5cb`), vault `agf-studio`, à 1400 × 880 puis 375 × 812.

## Qui

- Un product owner novice, non technique, qui ne connaît pas agf-method : le rôle joué pendant le parcours, par un agent de code.
- Le product owner d'agf-studio : destinataire des propositions, qui les tranche.

## Ce que dit le document

- L'application paraît calme et soignée, mais c'est « une armoire bien rangée » pour qui connaît déjà la méthode, pas un endroit où commencer à travailler (§ 1) `[observé]`.
- Rien ne dit ce qu'est agf-studio, ce qu'est un vault ni par où commencer ; « Reprendre le travail sur votre produit » suppose un travail déjà commencé (§ 2) `[observé]`.
- La première question à poursuivre parle de jetons GitLab, de MongoDB et d'IDs, avec « Responsable : PM » ; le nouveau venu ne sait pas si elle le concerne (§ 2) `[observé]`.
- Les compteurs 8 / 45 / 53 ne disent pas ce qu'ils comptent et ne sont pas cliquables (§ 2) `[observé]`.
- Types et statuts sont en anglais et en capitales (ACCEPTED, SUPERSEDED, IN-PROGRESS) dans une interface en français ; les pastilles ont l'air cliquables sans l'être (§ 2) `[observé]`.
- L'entrée « Aide méthode à venir » annonce qu'il n'y a pas d'aide, là où l'on en cherche (§ 2) `[observé]`.
- Le PRD porte des chemins de fichiers et des marques d'origine presque à chaque paragraphe ; les liens entre artefacts ne sont que des IDs ; « Liens de cet artefact » ne dit pas à quoi sert l'artefact (§ 3) `[observé]`.
- Ce qui marche : la mise en page de lecture, des pages rapides, les onglets, « Ouvrir la question » depuis l'accueil (§ 3) `[observé]`.
- Aucun bouton « Répondre » sur une question, et rien ne dit que la réponse passe par la conversation (§ 4) `[observé]`.
- Le panneau Conversation dit « La conversation n'est pas disponible sur ce serveur » avec un bouton « Actualiser » sans effet ; la conversation exige `agf-studio.runtime=local-ephemeral`, un seul espace déclaré, Docker et un jeton Copilot, et `GET /api/v1/local-spaces` répond 404 `local-mode-disabled` (§ 4) `[observé]`.
- Product Delivery montre des noms de dossiers dans le désordre, pas des titres ni un regroupement par statut ; l'historique montre des messages de commit ; le vocabulaire mélange vault, artefact, Product Knowledge, Repositories liés, Branch, Remote (§ 4) `[observé]`.
- `/overview/resumption` met 5 848 ms, les autres appels mesurés moins de 40 ms ; les onglets ouverts disparaissent au rechargement ; deux boutons ouvrent la conversation ; deux clics sur un résultat de recherche juste après la saisie n'ont rien ouvert, cause non établie (§ 5) `[mesure]` `[observé]`.
- La navigation mêle capitales, dossiers en minuscules et un lien souligné : on ne distingue pas un document, un dossier et une page (§ 5) `[observé]`.
- Six améliorations rapides, de la plus utile à la moins utile : expliquer la conversation indisponible, accueillir en quelques lignes, traduire le jargon, « Répondre » sur une question, titres groupés par statut dans Product Delivery, masquer par défaut sources et code dans la lecture (§ 6) `[hypothèse]`.
- Les agents, cœur du produit, n'ont pas pu être essayés : la conversation est éteinte dans le profil local par défaut (§ 7) `[observé]`.

## Pistes

- Une opportunity sur la conversation indisponible : en dire la cause et la façon de l'activer, au lieu d'un bouton « Actualiser ».
- Rattacher l'accueil du nouveau venu au guide de premier usage (`opp-030`, `ftr-004`).
- Une opportunity sur les mots de l'interface : statuts, types, compteurs, jargon des questions, titres à côté des IDs.
- Une opportunity sur les onglets retrouvés au rechargement, que `req-086` et `req-087` excluent aujourd'hui.
- Une opportunity sur « Répondre » depuis une question.
- Des bugs possibles : lenteur de la reprise, deux boutons de conversation, clic de recherche sans effet.

## Questions ouvertes

- Qui est le public du profil local par défaut : un product owner seul, ou une équipe avec un tech lead qui active la conversation ?
- Les statuts et les types restent-ils les mots de la méthode, écrits tels quels (`design#cp1`), ou s'affichent-ils traduits ?
- La note ne dit pas si le parcours a été rejoué sur un back end où la conversation est allumée.
