---
id: ftr-016
type: feature
title: Parcourir le graphe global du vault
status: draft
template_version: 1
slice: null
budget_days: null
opportunity: null
outcomes: []
depends_on: [ftr-001, ftr-003]
---

# ftr-016 · Parcourir le graphe global du vault

## Pourquoi

Le product owner et le business analyst disposent déjà du graphe local d'un artefact, mais ne peuvent pas parcourir la connaissance entière depuis ses relations. Cette feature couvre le graphe global prévu dans la tranche partagée par prd#d44, après la consultation ftr-003 [document]. Sa préparation n'anticipe pas la disponibilité de l'habilitation partagée.

## Résultat attendu

Un membre autorisé parcourt tous les artefacts du vault courant, y compris les isolés, puis ouvre celui qu'il veut lire ; une lecture indisponible ne se confond pas avec un vault vide.

## Solution

**Dans le périmètre**

- Vue de tous les artefacts et liens du vault courant.
- Ouverture d'un artefact depuis son point et signalement des références absentes.
- Accès depuis la navigation de l'espace ; états de chargement, vide, indisponibilité réessayable et refus d'accès, avec accès au clavier et restitution textuelle des relations.

**Exclu**

- Le code graph, distinct du graphe des artefacts.
- Les filtres par type ou statut, exclus de req-023 ; aucune réduction silencieuse à un sous-graphe.
- Les relations entre plusieurs vaults, la création de droits partagés et l'édition manuelle des liens.
- Le mobile et ses critères de livraison (prd#d52).

**Contraintes et pièges**

- Seuls les liens du frontmatter sont représentés (cap-navigation#d1, adr-016) ; une citation dans le corps n'est pas un lien.
- L'autorisation du vault précède la lecture, y compris lorsque des lectures simultanées sont mutualisées ; le changement d'espace retire les données précédentes.
- La livraison partagée dépend de l'accès réel de ftr-001 (utilisateur et viewer habilités, révocation et panne du fournisseur) et de la lecture du vault de ftr-003 ; leur preuve locale ou un adapter demo ne suffit pas. Ces dépendances restent à vérifier sur le déploiement partagé.
- La projection temporaire dérivée relève de l'exception proposée adr-026 à adr-018 ; elle ne devient ni source éditable ni copie durable. Les accès respectent req-042, aucun secret n'est renvoyé ni journalisé (req-032), les transports suivent req-035 et le contenu projeté est chiffré avant stockage suivant les standards cités dans adr-026.
- La lecture reste complète ou indisponible sous les limites d'adr-015 et la cohérence du clone de lecture (adr-023). Aucun seuil arbitraire de nombre de points ne remplace la couverture entière.
- Sur bureau, req-038 impose WCAG 2.2 AA, clavier et lecteur d'écran compris. req-037 impose LCP ≤ 2,5 s, INP ≤ 200 ms et CLS ≤ 0,1 au 75e centile sur l'espace d'agf-studio, pour la tranche partagée ; les mesures locales ne prouvent pas cette livraison (cap-nfr#d5).

## Évolutions d'interface

| Interface | Fichier | Nature | Story |
|---|---|---|---|
| vault-graph | vault-graph.yaml | compatible | |

## Terminé quand

1. Le graphe correspond aux artefacts et liens du vault, sans dupliquer une paire orientée (req-023#ac1, req-023#ac5), avec deux traits pour les liens réciproques, sans auto-lien ni citation du corps (req-023#ac10 à req-023#ac12).
2. Les artefacts isolés, les liens absents et le vault vide sont représentés explicitement (req-023#ac2 « Un artefact sans lien », req-023#ac4 « Un lien vers un ID absent du vault `[hypothèse]` », req-023#ac6 « Un vault sans artefact »).
3. Choisir un point ouvre son artefact, y compris au clavier (req-023#ac3 « Aller à un artefact », req-038).
4. Une lecture échouée permet de réessayer et ne produit ni faux vide ni résultat partiel (req-023#ac7 « Une lecture indisponible ne devient pas un graphe vide »).
5. Sur la tranche partagée, l'accès refusé, la révocation et le changement de vault ne révèlent aucun point étranger (req-023#ac8, req-023#ac9, req-042) ; les dépendances ftr-001 et ftr-003 sont éprouvées avec les droits réels, y compris sur suivi et résultat temporaires.
6. Sur le déploiement partagé, le graphe entier de l'espace d'agf-studio respecte les mesures de req-037 et la vérification automatisée et manuelle de req-038 ; son nombre de points et de liens est relevé avec la preuve.

## Hypothèses

- Le contrat asynchrone et les budgets de sa projection MongoDB temporaire restent révisables jusqu'aux revues indépendantes d'adr-026 ; la rétention proposée est de cinq minutes. Le choix de stockage de ftr-016#d3 ne vaut ni acceptation d'adr-026 ni autorisation d'activer une route partagée [hypothèse].
- Les commandes de zoom et recentrage et le complément textuel réutilisent les interactions accessibles du graphe local, adaptés à la surface centrale de sc-008 ; aucune bibliothèque n'est imposée [hypothèse].

## Décisions

- **d1** · 2026-11-02 · Verdict global : faible — revue fraîche edge-case-hunter du brouillon et de req-023 : le nominal, les isolés, les doublons, les absents et le vide sont décrits ; l'échec de lecture, le changement de vault en vol et le refus d'accès ne le sont pas. Les citations du corps, les deux sens et les auto-liens doivent être réconciliés avec cap-navigation#d1 et req-022 avant découpage.
  - Raison : [edge-case-hunter] élevée · Lecture échouée ou réponse ancienne après changement de vault (req-023) — Un résultat partiel ou étranger peut passer pour complet. Correction : préciser indisponibilité, remise à zéro et isolation. [edge-case-hunter] élevée · Demande sans autorisation du vault (req-023) — Des identités et relations peuvent être révélées. Correction : refuser avant toute lecture. [edge-case-hunter] moyenne · Références du corps et liens réciproques (req-023#ac1, req-023#ac5) — Des implémentations rendent des graphes différents. Correction : expliciter les conventions existantes. Dimensions : chemins mince ; frontières mince ; nominal correcte. Aucun constat sur filtres ou mobile, explicitement exclus.
  - Décidé par : exécution headless
- **d2** · 2026-11-02 · [déclaré] Le coordinateur retient un contrat partagé conforme : travail asynchrone si nécessaire, identifiants techniques dans les URI et réponses rapides ; l'exception REST locale n'est pas étendue. Le delta vault-graph suit donc POST avec vault dans le corps, suivi et résultat adressés par UUID, en réutilisant les lectures CLI, budgets et verrous existants. adr-026 porte cette proposition, à faire relire avant gel.
  - Raison : Instruction explicite du coordinateur après lecture de ck:2-architecture#2-3-conception-d-api-rest@a02aa42 et de la portée limitée d'adr-008.
  - Décidé par : exécution headless
- **d3** · 2026-11-02 · [déclaré] Le coordinateur retient MongoDB existant pour une projection dérivée temporaire de transfert nodes/edges, liée au vault, à sa révision et au job ; c'est une exception limitée à l'interdiction de copie d'adr-018, pas une absence de copie. Aucun Markdown, frontmatter brut ou second référentiel éditable. La proposition d'expiration passe de 60 secondes à cinq minutes pour la revue indépendante ; aucun gel ni breakdown avant les revues d'architecture et adversariale.
  - Raison : Instruction explicite de reprise : autorisation sur chaque accès, bornes d'octets/mémoire/jobs, expiration applicative stricte et purge TTL, absence de réutilisation entre vaults, chiffrement et dépendances partagées ftr-001/ftr-003 explicites.
  - Décidé par : exécution headless
- **d4** · 2026-11-06 · [hypothèse] La première marche du graphe global est la story autonome sty-135 sur le profil local : une lecture synchrone `GET /api/v1/vaults/{vault}/graph` qui réutilise `links artefacts` et `links graph` sous le limiteur existant et le schéma de nœuds et de traits de `vault-graph.yaml` (plus `family`). Le contrat asynchrone, la projection temporaire et adr-026 restent ceux de la tranche partagée ; q1, q4 et q5 restent ouvertes.
  - Raison : Livrer le graphe global sur le profil local sans attendre l'habilitation partagée ni le contrat asynchrone, sous délégation du product owner (2026-11-06).
  - Décidé par : analyst, sous délégation du product owner, 2026-11-06

## Questions ouvertes

- **q1** · 2026-11-01 · open · Quel contrat de lecture et quels états d'écran réalisent la vue globale sans charger une seconde fois les mêmes données de la méthode ?
  - Posée par : exécution headless
  - Responsable : Architect et UX Designer
  - Bloquante : oui
  - Réponse partielle : ftr-016#d2, ftr-016#d4
- **q4** · 2026-11-02 · open · La revue indépendante confirme-t-elle adr-026 (exception de projection temporaire à adr-018), les cinq minutes de rétention proposées et les bornes d'octets/mémoire/jobs du contrat, ainsi que les preuves d'habilitation partagée ftr-001 et de lecture ftr-003 avant livraison ? Le choix MongoDB est fixé par ftr-016#d3 ; sa réalisation et l'enveloppe doivent être vérifiées avant gel.
  - Posée par : exécution headless
  - Responsable : Architect et reviewer indépendant
  - Bloquante : oui
- **q5** · 2026-11-02 · open · Quel mécanisme prouve la borne mémoire du calcul et du transfert dans le back end Java ? Les enveloppes proposées du contrat ne sont pas un quota heap par job garanti : un simple compteur d'octets de sortie ne borne pas les objets du parseur. La revue doit choisir un mécanisme vérifiable (traitement en flux et allocations contrôlées, ou isolation) et sa preuve sous charge avant gel ; les dépassements rendent le graphe indisponible, jamais tronqué.
  - Posée par : exécution headless
  - Responsable : Architect et reviewer indépendant
  - Bloquante : oui
