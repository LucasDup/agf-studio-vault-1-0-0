---
id: sty-005
type: story
title: "Une écriture du journal refusée quand le service de signature échoue ne laisse aucune trace et peut être rejouée"
status: dropped
template_version: 3
requirements: [req-003]
depends_on: [sty-004]
role: builder
repositories: [bmad-ihm]
---

# sty-005 · Une écriture du journal refusée quand le service de signature échoue ne laisse aucune trace et peut être rejouée

## Description

L'écriture d'un événement dans le journal d'approbations est refusée sans aucune trace quand le service de signature est en erreur ou ne répond pas dans son délai, puis l'événement rejoué est chaîné sans rupture, pour `req-003`.

## Critères d'acceptation

- `req-003#ac1` — la totalité du critère
- `req-003#ac2` — la totalité du critère
- `req-003#ac3` — la totalité du critère

1. **Le délai d'attente du service de signature est un réglage du produit** (`sty-005#c1`)
   **Étant donné** un délai d'attente réglé dans la configuration du produit
   **Quand** le service de signature ne répond pas dans ce délai
   **Alors** l'écriture est refusée à l'expiration de ce délai et non plus tard

## Limites

- À ne pas modifier : l'écriture d'un événement quand le service de signature répond, et la déduplication d'un événement déjà écrit.
- À ne pas modifier : la copie WORM d'une entrée déjà écrite.

## Références

- ftr-001 — Périmètre, Terminé quand 5 et ftr-001#q2 (la valeur du délai d'attente)
- adr-002 — le journal est chaîné et signé par le service de signature
- architecture#q11 — l'écriture concurrente est hors de cette story
- `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/eventlog/EventLogWriter.java` — écriture du journal
- `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/infrastructure/crypto/VaultTransitSigner.java` — appel du service de signature

## Questions ouvertes

- **q1** · 2026-10-20 · open · Quelle valeur du délai d'attente du service de signature faut-il régler ? Aucun requirement ne la fixe (req-003) et aucun délai n'est configuré aujourd'hui [observé] ; la même question est ouverte sur la feature (ftr-001#q2). Un test de req-003#ac2 prend une valeur de test, la valeur de production reste à décider.
  - Posée par : exécution headless
  - Responsable : architecte
  - Bloquante : non
- **q2** · 2026-10-20 · open · Une écriture refusée par le service de signature laisse-t-elle l'identifiant de l'événement dans la table de déduplication ? [hypothèse] oui aujourd'hui : l'écriture du journal passe par une source de données à validation automatique, hors de la transaction du service ; le rejeu de l'événement renverrait alors une ligne absente au lieu d'une nouvelle entrée. Un test de req-003#ac1 et req-003#ac3 le confirme ou l'infirme, et un défaut confirmé est signalé par un bug.
  - Posée par : exécution headless
  - Responsable : architecte
  - Bloquante : non

## Décisions

- **d1** · 2026-10-20 · Story abandonnée le 2026-10-20 : la feature ftr-001 est abandonnée, le produit est réorienté en agf-studio, une interface de lecture des vaults agf-method ; la chaîne de preuve de BMAD-IHM sort de la direction du produit.
  - Raison : Décision du product owner d'agf-studio, voir inbox/cadrage-agf-studio-2026-10-20.md, section 2, point 4.
  - Décidé par : coordinateur
- **d2** · 2026-10-20 · Passage au statut dropped confirmé : Une décision enregistre pourquoi le ticket est `dropped` (retiré de la feature, ne sera pas corrigé, doublon).
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
