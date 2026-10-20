# Historique : design

Décisions et questions sorties de l'artefact ou conservées de la session : répondues, abandonnées, remplacées, corrigées ou jugées utiles à tous.
Ce fichier est écrit par les scripts, jamais à la main.

## Décisions

## Questions ouvertes

Origine : design · answered
- **q1** · 2026-10-20 · answered · Le design system de l'entreprise (Propulsion 8.1.0, déclaré obligatoire pour toute UI dans ck:6-developpement-frontend-angular@7599d1c) n'est pas utilisé : le produit s'appuie sur Angular Material 20.2 avec des tokens propres (bmad-ihm:frontend/package.json, bmad-ihm:frontend/src/styles.scss). Le produit relève-t-il de ce standard ? Si oui, quelle exception acter, avec sa raison et une date de revue, ou quelle migration prévoir ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : oui
  - Réponse : design#d1
  - Texte de la réponse : agf-studio emploie le design system « Agentic Factory » à la place du design system de l'entreprise (Propulsion), à titre d'exception ; le design est réécrit sur lui le 2026-10-20 et ne reprend plus les tokens du code hérité. Décision du product owner, [déclaré].

Origine : design · dropped
- **q2** · 2026-10-20 · dropped · Les tokens du code portent les noms de Material 3 et du produit (md-sys-color-primary, bmad-ground, space-4), alors que la convention de la méthode demande un préfixe de groupe (couleur-, espace-, rayon-, ombre-) pour un token propre au produit. Faut-il garder les noms du code, que les builders et les tests retrouvent dans le CSS, ou renommer ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
  - Raison : Question sur les noms des tokens du code hérité (Material 3, bmad-ground) : le design repose désormais sur les tokens du design system Agentic Factory, qui gardent leur nom ; les tokens du code ne sont plus le design (design#d1).

Origine : design · dropped
- **q3** · 2026-10-20 · dropped · Quelle typographie fait foi ? La spécification UX donne des graisses (600 et 400) et des interlignages en pixels (44 px pour 36 px, 24 px pour 16 px), alors que le code ne définit que des rapports d'interlignage (1,5 et 1,6), aucune graisse dans les tokens, et écrit en dur des tailles propres aux écrans (26, 15, 11 et 28 px) dans bmad-ihm:frontend/src/styles/patterns.scss. Les rôles typographiques manquants (titres de section, surtitre, valeur d'indicateur) doivent-ils devenir des tokens ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
  - Raison : Question sur la typographie du code hérité (Inter, tailles écrites en dur) : la typographie vient désormais des styles nommés du design system Agentic Factory (Bricolage Grotesque, Hanken Grotesk, JetBrains Mono) ; ce que ce design system laisse sans style est repris par de nouvelles questions.

Origine : design · dropped
- **q4** · 2026-10-20 · dropped · Des couleurs sont écrites en dur hors des tokens, alors que la spécification et la gouvernance des tokens l'interdisent : pastilles de rôle (#37474F, #1B5E20, #BF360C, #4A148C), états de chaîne (#D1FAE5, #065F46, #FEE2E2, #7F1D1D, #F3F4F6, #374151), fond du panneau d'historique (#fbfcfe). Faut-il les promouvoir en tokens, et les pastilles de rôle gardent-elles des couleurs hors de la palette ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
  - Raison : Question sur les couleurs écrites en dur dans les composants du code hérité (pastilles de rôle, états de chaîne) : ces composants ne font plus partie du produit (rôles et chaîne de preuve hors périmètre, prd#d2) et toute couleur du design vient de tokens nommés du design system.

Origine : design · dropped
- **q5** · 2026-10-20 · dropped · Quels rayons de coin font foi ? La spécification fixe 8 px pour les cartes et 12 px pour les boutons, alors que le code écrit en dur 8 px sur les boutons du produit, 12 px sur les cartes et tables, 14 px sur la feuille de contenu et 999 px sur les pastilles (bmad-ihm:frontend/src/styles/patterns.scss, bmad-ihm:frontend/src/app/shared/components/app-shell/app-shell.component.scss).
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
  - Raison : Question sur les rayons de coin du code hérité (8, 12, 14 px) : les rayons viennent désormais du design system Agentic Factory (0, 4, 8 et 999 px) ; son ambiguïté sur la forme d'un tag est reprise par une nouvelle question.

Origine : design · dropped
- **q6** · 2026-10-20 · dropped · Quelle taille minimale pour les cibles cliquables ? La spécification annonce 44 px par 44 px pour l'accessibilité et 40 px de hauteur minimale pour les boutons, alors que le bouton du produit mesure 36 px de haut (bmad-ihm:frontend/src/styles/patterns.scss).
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
  - Raison : Question sur la taille des cibles cliquables du bouton du code hérité (36 px contre 44 px de la spécification UX) : ce bouton et cette spécification ne sont plus la source ; le bouton du design system mesure 36 px, et la cible tactile n'est pas un sujet d'un outil de poste de travail (experience, Fondations).

Origine : design · corrected
- **q16** · 2026-10-20 · open · Quelle largeur pour le panneau latéral de la page d'un artefact (liens et graphe local), peut-il se replier, et que devient-il quand la fenêtre est étroite ? Le design système ne donne que ses fonds, son filet et son rayon (cp4).
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non

Origine : design · corrected
- **q10** · 2026-10-20 · open · Les six familles de pastilles (À venir, Prêt, Actif, Bloqué, Terminé, Retiré) distinguent-elles assez les 14 statuts ? Faut-il distinguer « Prêt » de « Actif » d'un coup d'œil, in-progress peut-il prendre photon (le design system le range sous « en bonne voie »), et quel rang pour promoted, statut calculé d'une opportunity que resolve.py ne liste pas ? Le rangement vient d'une analyse de la coordination, pas d'une source du design system [hypothèse].
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
