---
id: ftr-001
type: feature
title: La chaîne de preuve se démontre en CI
status: dropped
template_version: 4
kpis: []
depends_on: []
---

# ftr-001 · La chaîne de preuve se démontre en CI

## Pourquoi

Le demandeur du produit, CTO d'une banque régulée, doit démontrer les quatre Scénarios d'acceptation réglementaires devant la Direction des Risques et de la Conformité, et les tests qui les portent n'ont jamais été vus passer dans le pipeline censé les garder [document] (`prd`, section Périmètre ; opp-010).
Cette feature est la première livrée : elle rend la démonstration réglementaire possible, et elle pose les tests des échecs de la signature du journal d'approbations, sur lesquels la feature « La chaîne de preuve est observable » s'appuie.
Elle concerne le demandeur, l'équipe de développement qui garde la branche par défaut, et l'Auditeur dont l'Export forensique doit se vérifier hors du système.

## Résultat attendu

Le demandeur montre à la Direction des Risques et de la Conformité un pipeline vert où les quatre Scénarios d'acceptation réglementaires, dont l'Export forensique vérifié avec OpenSSL, s'exécutent sur un runner de la CI, et où un scénario en échec ou non exécuté empêche la fusion.
Aucun KPI n'existe encore dans le vault (`prd#q1`) : l'effet se décide par la démonstration, pas par une mesure.

## Périmètre

**Dans le périmètre**

- Les quatre Scénarios d'acceptation réglementaires s'exécutent à chaque pipeline de la branche par défaut et des merge requests vers elle, et leur échec, ou leur absence d'exécution, bloque la fusion.
- L'Export forensique d'un Projet se vérifie avec OpenSSL installé par le pipeline sur un runner qui ne l'embarque pas, et une archive altérée est rejetée.
- Les échecs du service de signature sur le Journal d'approbations sont démontrés par des tests : une écriture refusée ne laisse aucune trace, et le calcul rétroactif des hashes aboutit après une interruption.

**Hors périmètre**

- Les signaux d'alerte sur la chaîne de preuve (copie WORM, partitions, capture de snapshot) : ils relèvent de la feature qui suit celle-ci, la chaîne de preuve est observable.
- Les délais d'attente, coupe-circuits et nouvelles tentatives des appels sortants : ils relèvent de la feature d'exploitation bordée par des garde-fous.
- Le seuil d'accessibilité mesuré par le même job et l'audit d'accessibilité par un tiers : le premier relève des requirements d'accessibilité de `cap-nfr`, le second est une autre opportunity.
- Les autres trous de couverture relevés par les revues de code (contrôleur de l'export forensique, filtre de statut de validation, page « À propos ») : ils restent dans l'opportunity d'origine.

**Contraintes**

- Un scénario ignoré compte comme un échec : le job ne se termine en succès que si les quatre scénarios sont exécutés et réussis.
- La vérification de l'export se fait avec la seule clé publique contenue dans l'archive, sans appeler le produit, pour rester une vérification hors du système.

## Évolutions de contrat

Aucune.

## Terminé quand

1. Sur le pipeline de la branche par défaut, le job des Scénarios d'acceptation réglementaires réussit et son rapport liste quatre scénarios exécutés et réussis, aucun ignoré (req-001#ac1).
2. Une modification qui fait échouer le scénario de refus de l'auto-approbation met le pipeline de la merge request en échec et la rend non fusionnable ; sur un runner dont la base du banc de test est injoignable, le job échoue et le rapport nomme chaque scénario ignoré (req-001#ac2, req-001#ac3).
3. Sur un runner sans OpenSSL préinstallé, le job installe OpenSSL, l'archive exportée est acceptée (« Verification successful ») et le log indique la version utilisée ; sans OpenSSL, le scénario échoue en le nommant (req-002#ac1, req-002#ac3).
4. Un seul octet modifié dans le Journal d'approbations de l'archive suffit à la faire rejeter par OpenSSL, avec un code de sortie non nul (req-002#ac2).
5. Quand le service de signature est en erreur ou ne répond pas dans son délai, l'écriture d'un événement est refusée, le journal garde ses trois entrées et rien de l'événement n'est conservé ; une fois le service revenu, le rejeu de l'événement est chaîné sans rupture (req-003#ac1, req-003#ac2, req-003#ac3).
6. Interrompu à la cinquième entrée d'un journal de dix, le calcul rétroactif se termine en erreur sans être consigné réussi, et sa relance chaîne et signe les dix entrées sans rupture (req-004#ac2, req-004#ac3).

## Hypothèses

- Le banc de test (base de données, service de signature, annuaire de test) peut être hébergé par un runner de la CI [hypothèse].

## Questions ouvertes

- **q1** · 2026-10-20 · open · À quelle date la démonstration devant la Direction des Risques et de la Conformité est-elle attendue ? Aucune source ne la donne (prd#q7) ; elle fixe l'ordre de livraison de cette feature.
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
- **q2** · 2026-10-20 · open · Quel délai d'attente fixer pour le service de signature pendant l'écriture du journal d'approbations ? Aucun requirement ne le fixe (req-003 le renvoie à opp-004), et le contrôle sur req-003#ac2 ne se décide qu'avec une valeur.
  - Posée par : exécution headless
  - Responsable : architecte
  - Bloquante : non

## Décisions

- **d1** · 2026-10-20 · Revue cas limites de la feature et de ses requirements req-001 à req-004 : verdict global excellent, aucun constat critique ni élevé ; 4 constats moyens ou faibles, dont 1 reporté en question ouverte (q2).
  - Raison : Revue cas limites (edge-case-hunter) menée en exécution headless, sans sous-agent. Dimension revue cas limites : correcte. Constats : [edge-case-hunter] moyenne · délai d'attente du service de signature non fixé (req-003#ac2) — aucun requirement ne le fixe, le contrôle 5 de « Terminé quand » n'est pas décidable sans lui, reporté en q2. [edge-case-hunter] moyenne · job non planifié (req-001) — le cas d'un job des scénarios absent du pipeline (filtre de chemins) n'a pas de critère, seul l'ignoré par base injoignable est couvert (req-001#ac3). [edge-case-hunter] moyenne · écriture concurrente (req-003, req-004) — une écriture simultanée pendant l'indisponibilité du service, ou pendant le calcul rétroactif, n'a pas de critère (architecture#q11). [edge-case-hunter] faible · archive altérée ailleurs que dans le journal (req-002#ac2) — la clé publique ou la signature modifiées ne sont pas testées. Aucune correction appliquée : les requirements relèvent de agf-capability.
  - Décidé par : exécution headless
- **d2** · 2026-10-20 · Passage au statut validated confirmé : 3 à 6 contrôles « terminé quand » sont écrits, chacun observable sans ouvrir une story. ; Le périmètre a au moins une entrée sous « hors périmètre ». ; La checklist de la feature est validée. ; Chaque requirement qui nomme cette feature dans son champ `features` passe la checklist des requirements. ; La revue cas limites (`edge-case-hunter`) du skill review a été exécutée sur la feature et ses requirements et son verdict est enregistré dans les décisions ; l'architecte l'a aussi relue si elle touche l'architecture. ; Aucune question ouverte ne bloque le découpage en stories.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
- **d3** · 2026-10-20 · Découpage de ftr-001 en 6 stories, dans l'ordre : sty-001 (balle traçante : le job des scénarios s'exécute sur le runner avec la base du banc et OpenSSL installé), sty-002 (un scénario ignoré ou absent du rapport fait échouer le job), sty-003 (archive altérée rejetée, OpenSSL absent nommé), sty-004 (le job backend:test dispose d'une base et d'un service de signature), sty-005 (écriture du journal refusée sans trace, req-003), sty-006 (calcul rétroactif, req-004). En parallèle après sty-001 : sty-002 et sty-003 ; sty-004 est indépendant de sty-001 ; sty-005 puis sty-006 suivent sty-004. Les 13 critères de req-001 à req-004 sont cités, dont req-004#ac1 et req-004#ac4 que le « Terminé quand » ne nomme pas. Périmètre différé : l'écriture concurrente pendant l'indisponibilité du service de signature ou pendant le calcul rétroactif (architecture#q11), l'archive altérée ailleurs que dans le journal d'approbations (clé publique, signature) et la valeur du délai d'attente du service de signature (ftr-001#q2). sty-004 est une mise en place sans requirement propre, ajoutée parce que [observé] le job backend:test n'a aucun service alors que les tests d'intégration du journal visent une base PostgreSQL (question sty-004#q1). [hypothèse] la cause de l'ignorance des scénarios en CI est que la commande SQL du banc (E2E_PSQL_CMD) n'est pas définie dans le job, donc la base y est jugée injoignable.
  - Raison : Un découpage par verrou de la chaîne de preuve : d'abord faire exécuter réellement les quatre scénarios (aujourd'hui ignorés sans que le job échoue), ensuite garder cette exécution (ignoré ou absent = échec), en parallèle les preuves de l'export, puis les tests du journal qui supposent un job de test outillé. Ordre et parallélisme vérifiés contre les règles de tree-rules.md : première tranche sans prérequis, prérequis réels et sans cycle, tickets parallèles sur des jobs et des fichiers distincts, chaque ticket vérifié par des critères cités ou locaux.
  - Décidé par : exécution headless
- **d4** · 2026-10-20 · Feature abandonnée le 2026-10-20 : le produit est réorienté en agf-studio, une interface de lecture des vaults agf-method ; la chaîne de preuve de BMAD-IHM sort de la direction du produit.
  - Raison : Décision du product owner d'agf-studio, voir inbox/cadrage-agf-studio-2026-10-20.md, section 2, point 4.
  - Décidé par : coordinateur
- **d5** · 2026-10-20 · Passage au statut dropped confirmé : Une décision enregistre pourquoi la feature est `dropped`. ; Les requirements que seule cette feature met en œuvre sont retirés par le skill capability.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
