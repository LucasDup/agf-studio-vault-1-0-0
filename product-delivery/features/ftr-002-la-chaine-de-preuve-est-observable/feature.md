---
id: ftr-002
type: feature
title: La chaîne de preuve est observable
status: dropped
template_version: 4
kpis: []
depends_on:
  - ftr-001
---

# ftr-002 · La chaîne de preuve est observable

## Pourquoi

Le produit laisse délibérément la chaîne de preuve continuer quand une écriture annexe échoue, parce qu'un échec de traçabilité ne doit pas bloquer une Approbation : sans signal, une copie WORM manquante, une partition épuisée ou un snapshot perdu restent invisibles jusqu'à ce qu'un Auditeur les cherche [document] (opp-002 ; `architecture#q4`).
Cette feature est livrée après ftr-001 : ses signaux se démontrent sur les chemins d'échec que ftr-001 teste déjà (échecs de la chaîne, rejeu, reprise), et reprennent ce banc de test.
Elle concerne l'équipe de développement et l'exploitation, qui doivent savoir qu'une entrée manque, et l'Auditeur, qui ne voit aujourd'hui aucune trace d'un snapshot perdu.

## Résultat attendu

L'exploitation voit, dans les 15 minutes, qu'une entrée du Journal d'approbations n'a pas de copie WORM, que les partitions à venir s'épuisent ou qu'un snapshot n'a pas pu être capturé, et l'Auditeur retrouve cet échec dans l'audit trail de l'artefact concerné.
Aucun KPI n'existe encore dans le vault (`prd#q1`) : l'effet se décide par la démonstration de chaque signal, pas par une mesure.

## Périmètre

**Dans le périmètre**

- Un signal d'alerte lisible par l'exploitation compte les entrées du Journal d'approbations sans copie WORM plus de 15 minutes après leur écriture.
- Un signal d'alerte indique le nombre de partitions mensuelles à venir du Journal d'approbations et se met en alerte sous 6.
- Un signal d'alerte compte les échecs de capture de snapshot d'un artefact.
- L'Auditeur voit l'échec d'une capture de snapshot, avec sa date et le commit concerné, dans l'audit trail de l'artefact.

**Hors périmètre**

- L'acheminement du signal vers l'astreinte (règle d'alerte, outil de notification) : il relève de l'exploitation.
- La nouvelle tentative d'une copie WORM avant de la signaler : elle relève de la feature d'exploitation bordée par des garde-fous.
- Le choix de refuser l'Approbation quand la copie WORM échoue définitivement : le comportement actuel, qui laisse l'Approbation aboutir, reste tel quel (`architecture#q4`).
- La reprise de la maintenance des partitions, le partitionnement du journal du système, l'échec de la copie WORM d'un snapshot et l'échec d'écriture de l'événement d'export : les signaux ne les couvrent pas, ils restent dans l'opportunity d'origine.

**Contraintes**

- Un signal observe sans modifier le comportement qu'il surveille : un échec de copie WORM ou de snapshot ne bloque toujours pas l'Approbation en cours.
- La fenêtre de 15 minutes est la même pour les trois signaux, afin que l'exploitation lise une seule échéance.

## Évolutions de contrat

Aucune.

## Terminé quand

1. Pour une entrée écrite à 10 h 00 dont la copie WORM a échoué, le signal indique une entrée sans copie à 10 h 16 et aucune à 10 h 14 (req-005#ac1, req-005#ac2).
2. Avec deux entrées sans copie et une entrée copiée, le signal en compte deux ; quand toutes les copies sont confirmées, il en compte zéro (req-005#ac4, req-005#ac3).
3. Un journal à 6 partitions à venir n'est pas en alerte ; à 5 partitions, 15 minutes après le passage sous le seuil, le signal indique 5 et est en alerte ; une fois les partitions recréées pour atteindre 12, l'alerte disparaît (req-006#ac1, req-006#ac2, req-006#ac3).
4. Un contenu illisible chez le serveur Git, ou une base qui refuse le snapshot, fait apparaître un échec de capture dans le signal 15 minutes plus tard (req-007#ac1, req-007#ac2).
5. Une capture réussie, ou un événement déjà capturé et rejoué, n'ajoute aucun échec au signal (req-007#ac3, req-007#ac4).
6. L'Auditeur ouvre l'audit trail d'un artefact et y lit l'entrée « capture du snapshot échouée » avec le commit et la date ; une capture réussie n'en laisse aucune (req-008#ac1, req-008#ac2).

## Hypothèses

- L'exploitation lit les signaux par le point de métriques que le back end expose déjà, et l'entrée d'échec s'ajoute à la réponse existante de l'audit trail : aucun contrat nouveau, d'où « Aucune. » plus haut [hypothèse].

## Questions ouvertes

- **q1** · 2026-10-20 · open · Les signaux d'alerte et l'entrée d'échec de l'audit trail créent-ils ou changent-ils un contrat (point de métriques, API HTTP du BFF, `architecture#q10`) ? La feature écrit « Aucune. » sous l'hypothèse que non ; l'architecte confirme ou ajoute les lignes de « Évolutions de contrat ».
  - Posée par : exécution headless
  - Responsable : architecte
  - Bloquante : non
- **q2** · 2026-10-20 · open · Que devient un signal d'alerte quand l'échec est réparé : une entrée copiée en WORM après 15 minutes, ou un snapshot capturé au rejeu d'un événement dont la première capture avait échoué ? Le signal revient-il à zéro, et l'entrée « capture du snapshot échouée » reste-t-elle dans l'audit trail ? Aucun critère de req-005, req-007 ou req-008 ne le dit.
  - Posée par : exécution headless
  - Responsable : analyste
  - Bloquante : non

## Décisions

- **d1** · 2026-10-20 · Revue cas limites de la feature et de ses requirements req-005 à req-008 : verdict global excellent, aucun constat critique ni élevé ; 5 constats moyens ou faibles, dont 1 reporté en question ouverte (q2).
  - Raison : Revue cas limites (edge-case-hunter) menée en exécution headless, sans sous-agent. Dimension revue cas limites : correcte. Constats : [edge-case-hunter] moyenne · reprise après échec (req-005, req-007#ac4) — une entrée sans copie qui est copiée plus tard, ou un snapshot en échec capturé au rejeu, n'a pas de critère : le signal revient-il à zéro, l'entrée d'échec de l'audit trail reste-t-elle ? reporté en q2. [edge-case-hunter] moyenne · limite de mois et fuseau (req-006) — le passage au mois suivant retire une partition à venir ; le fuseau du « mois en cours » n'est pas dit. [edge-case-hunter] moyenne · absence de données (req-006) — un journal sans aucune partition à venir ou non partitionné n'a pas de critère. [edge-case-hunter] faible · limite des 15 minutes (req-005#ac1, req-005#ac2) — la minute exacte 10 h 15 n'est pas tranchée. [edge-case-hunter] faible · rôle non autorisé (req-008) — un Lecteur ou un Validateur qui ouvre l'audit trail n'a pas de critère. Aucune correction appliquée : les requirements relèvent de agf-capability.
  - Décidé par : exécution headless
- **d2** · 2026-10-20 · Feature abandonnée le 2026-10-20 : le produit est réorienté en agf-studio, une interface de lecture des vaults agf-method ; la chaîne de preuve de BMAD-IHM sort de la direction du produit.
  - Raison : Décision du product owner d'agf-studio, voir inbox/cadrage-agf-studio-2026-10-20.md, section 2, point 4.
  - Décidé par : coordinateur
- **d3** · 2026-10-20 · Passage au statut dropped confirmé : Une décision enregistre pourquoi la feature est `dropped`. ; Les requirements que seule cette feature met en œuvre sont retirés par le skill capability.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
