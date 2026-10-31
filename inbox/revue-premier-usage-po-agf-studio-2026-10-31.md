# Premier usage d'agf-studio par un product owner novice · 2026-10-31

Document source déposé dans l'inbox le 2026-10-31. Il rapporte un parcours de l'application réelle (pas de la maquette) joué dans la peau d'un nouveau product owner, non technique, qui ne connaît pas agf-method et très peu les agents, les skills et l'IA.
Ce qui est vu dans l'application est `[observé]` ; ce qui est proposé est `[hypothèse]`, à trancher par le product owner.

Conditions : back end `agf-studio-back` (jar du 2026-10-31, profil `local`) et front `agf-studio-front` (`ng serve`, branche `main`, commit `65ea5cb`), vault `agf-studio`, navigateur intégré, 1400 × 880 puis 375 × 812. Parcours : accueil, recherche, PRD, ftr-008, req-035, question sty-055#q2, historique et comparaison du PRD, Repositories liés, Product Delivery, panneau Conversation, affichage mobile.

## 1. Impression d'ensemble

L'application paraît calme et soignée, on sent un vrai produit. Mais un nouveau venu ne comprend pas ce qu'on attend de lui : c'est une armoire bien rangée pour qui connaît déjà la méthode, pas un endroit où commencer à travailler. La seule chose qui l'aurait aidé, la conversation, n'est pas disponible dans le profil local par défaut `[observé]`.

## 2. Les trente premières secondes

- « Reprendre le travail sur votre produit » suppose qu'on a déjà commencé. Rien ne dit ce qu'est agf-studio, ce qu'est un « vault », ni par où commencer `[observé]`.
- La première question à poursuivre parle de jetons GitLab, de MongoDB, de sty-055, ftr-007 et architecture#q29. Elle est marquée « Responsable : PM » : le nouveau PO ne sait pas si c'est lui, ni comment y répondre `[observé]`.
- Les compteurs 8 / 45 / 53 (En cours / Prévu / En vigueur) ne disent pas ce qu'ils comptent et ne sont pas cliquables `[observé]`.
- Le tableau des artefacts parle la langue de la méthode (adr, spike, prd, capability, journey, opportunity) avec des statuts en anglais et en capitales (ACCEPTED, SUPERSEDED, IN-PROGRESS) dans une interface en français. Les pastilles ont l'air cliquables sans l'être `[observé]`.
- « Aide méthode à venir » est exactement là où l'on cherche de l'aide, et annonce qu'il n'y en a pas encore `[observé]`.

## 3. La lecture des artefacts

- Le PRD est difficile à lire pour un PO : presque chaque paragraphe porte des chemins de fichiers (`agf-studio-back:src/main/java/fr/bpifrance/…`) et des marques `[déclaré]` / `[observé]` `[observé]`.
- Les liens entre artefacts ne sont que des ID (`req-043`, `adr-065`, `prd#d41`) : il faut cliquer pour savoir de quoi il s'agit `[observé]`.
- « Liens de cet artefact » se déplie mais ne montre que le nom et l'ID de l'artefact lui-même ; on ne comprend pas à quoi il sert `[observé]`.
- Ce qui marche bien : la mise en page de lecture et la typographie, des pages qui s'ouvrent vite, les onglets pour garder plusieurs documents ouverts, et « Ouvrir la question » depuis l'accueil qui amène directement sur la question surlignée `[observé]`.

## 4. Ce qu'un PO voudrait faire

- Répondre à une question : la carte de la question montre qui l'a posée, le responsable et si elle bloque, mais aucun bouton « Répondre ». Rien ne dit que la réponse passe par la conversation `[observé]`.
- Discuter avec un agent : le panneau affiche « La conversation n'est pas disponible sur ce serveur » avec un bouton « Actualiser » qui n'y change rien. On ne sait pas si c'est une panne, un droit manquant ou un réglage à faire `[observé]`. Côté technique, la conversation exige `agf-studio.runtime=local-ephemeral`, un seul espace déclaré dans `agf-studio.local-spaces`, Docker et un jeton Copilot ; `GET /api/v1/local-spaces` répond 404 `local-mode-disabled` `[observé]`.
- Suivre la livraison : Product Delivery montre des noms de dossiers (`ftr-003-lire-la-connaissance-de-son-produit`) dans le désordre (003, 005, 008, 002, 009), pas les titres ni un regroupement par statut `[observé]`.
- Comprendre l'historique : les entrées sont des messages de commit (« NFR req-031 à req-040 dans cap-nfr, q3 et q4 répondues (agf-capability) »). La comparaison de deux versions fonctionne, mais le résultat s'affiche loin sous la liste sans aucun signal, et le texte barré en masse inquiète plus qu'il n'éclaire `[observé]`.
- Le vocabulaire mélange anglais et termes techniques : « vault », « artefact », « Product Knowledge », « Repositories liés », « Branch », « Remote » `[observé]`.

## 5. Aspérités qu'un nouveau venu remarque

- Le bloc « Questions à poursuivre » met environ 6 s à apparaître (`/overview/resumption` : 5 848 ms) alors que les autres appels mesurés répondent en moins de 40 ms `[observé]`.
- Les onglets ouverts disparaissent au rechargement de la page `[observé]`.
- Deux boutons font la même chose : « Ouvrir la conversation » dans la page et « Conversation » dans le coin `[observé]`.
- Deux fois, un clic sur un résultat de recherche juste après la saisie n'a rien ouvert ; un second clic, ou un clic quand le champ n'a plus le focus, a fonctionné. Cause non établie `[observé]`.
- La navigation mêle des capitales (ARCHITECTURE, PRD), des dossiers en minuscules (architecture, kpis) et un lien souligné (Repositories liés) : on ne distingue pas un document, un dossier et une page `[observé]`.

## 6. Améliorations rapides proposées, de la plus utile à la moins utile

1. Expliquer la conversation indisponible : « La conversation n'est pas activée sur ce poste. Demandez à votre tech lead. », au lieu d'un seul bouton « Actualiser » `[hypothèse]`.
2. Accueillir le nouveau venu : quelques lignes sur ce qu'est agf-studio, ce qu'il contient et trois premiers gestes ; remplir « Aide méthode », ne serait-ce qu'avec le glossaire `[hypothèse]`.
3. Traduire le jargon à l'écran : types et statuts en français, titre à côté de chaque ID, infobulle sur chaque compteur `[hypothèse]`.
4. Ajouter « Répondre » sur une question, qui ouvre la conversation avec la question déjà citée `[hypothèse]`.
5. Montrer les titres dans Product Delivery, regroupés par statut, plutôt que les noms de dossiers `[hypothèse]`.
6. Masquer par défaut les références aux sources et au code dans la lecture, avec un interrupteur pour les afficher `[hypothèse]`.

## 7. Ce qui n'a pas pu être testé

Les agents, cœur du produit, n'ont pas été essayés : la conversation est éteinte dans le profil local par défaut et l'activer demande un jeton et Docker, hors de portée d'un PO. La maquette (`revue-app-agf-studio-2026-10-31/maquette/`) prévoit la conversation au premier plan ; aujourd'hui, la première expérience d'un nouvel utilisateur en est privée `[observé]`.
