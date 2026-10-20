---
id: sty-009
type: story
title: "Un vault configuré s'ouvre et la page d'un artefact montre son statut, son type, son corps et son fichier source"
status: draft
template_version: 3
requirements: [req-028, req-017, req-018, req-019]
depends_on: [sty-007, sty-008]
role: builder
repositories: [bmad-ihm]
---

# sty-009 · Un vault configuré s'ouvre et la page d'un artefact montre son statut, son type, son corps et son fichier source

## Description

Cette tranche la plus mince traverse le front, le back end, les scripts d'agf-method et le vault : le product owner choisit un vault configuré et lit la page d'un artefact, ouverte par son adresse, avec sa pastille de statut, son type en tag, son corps mis en forme et son fichier source, vers `req-028`, `req-017`, `req-018` et `req-019`.

## Critères d'acceptation

- `req-028#ac1`
- `req-017#ac1`
- `req-018#ac1`
- `req-018#ac4`
- `req-019#ac2`

1. **Un vault choisi s'ouvre, et la page d'un artefact s'ouvre par son adresse** (`sty-009#c1`)
   **Étant donné** « vault-a », un vault configuré qui contient le requirement « Export »
   **Quand** l'utilisateur choisit « vault-a », puis ouvre l'adresse de la page de ce requirement
   **Alors** la page s'affiche avec le titre « Export » `[hypothèse]`
2. **Le nom du vault et la clé de l'artefact sont validés avant tout processus** (`sty-009#c2`)
   **Étant donné** le back end démarré
   **Quand** on demande une page avec un nom de vault absent de la configuration, ou avec une clé qui n'est ni un ID ni le nom d'un document vivant, par exemple une clé qui commence par `--`
   **Alors** la demande est refusée par une erreur `vault-not-found` ou `invalid-key`
   **Et** aucun script d'agf-method n'est lancé
3. **Un script qui ne répond pas est arrêté à la limite de temps** (`sty-009#c3`)
   **Étant donné** un script d'agf-method qui ne répond pas
   **Quand** le back end l'appelle pour construire une page
   **Alors** l'appel est arrêté au bout de 10 secondes `[hypothèse]` et la lecture échoue
   **Et** le nombre de processus lancés en même temps ne dépasse pas la borne configurée

## Limites

- À ne pas faire : afficher le HTML du corps tel quel ; seul le corps assaini s'affiche (`req-018#ac4`).
- À ne pas faire : écrire les statuts, les types ou les champs de lien en dur ; ils viennent de la méthode (`adr-035`).
- À ne pas modifier : les artefacts du vault, que le produit lit sans les changer.

## Références

- experience#sc1, experience#sc4 — le choix du vault et la page d'un artefact ; experience#st6, experience#st7 pour le chargement et l'artefact introuvable
- design#cp1, design#cp2, design#cp9, design#cp11, design#cp16 — pastille de statut, tag, rendu du markdown, sélecteur de vault, chemin du fichier source
- contrat `vaults` (`vaults.yaml`) — liste des vaults configurés
- contrat `artifact` (`artifact.yaml`) — page d'un artefact
- adr-018 — le vault se lit par les scripts d'agf-method, appelés comme processus
- adr-033 — clés validées avant tout processus, appels de script bornés
- adr-035 — statuts, types et champs de lien lus par `resolve.py --artefact`, famille de pastille calculée par le back end
- adr-025 — les composants visibles suivent les classes du design system

## Questions ouvertes

- **q1** · 2026-10-20 · open · La page d'un artefact s'ouvre-t-elle par son adresse seulement tant que la liste des artefacts n'existe pas ? Cette story ne livre ni la liste ni un lien vers la page ; l'experience dit qu'on arrive à sc4 par une ligne de sc3, un point de sc5 ou de sc8, « ou son adresse » `[hypothèse]` (experience#sc4).
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
- **q2** · 2026-10-20 · open · Que fait la page d'un artefact quand le vault change entre les appels qui la composent (page, liens, historique), et à partir de combien d'artefacts la lecture sans cache devient-elle trop lente ? Cette tranche relit le vault à chaque appel et ne garde aucun cache (adr-027) ; la revue de ftr-005 a relevé la page composée de deux états du vault et le vault de plusieurs milliers d'artefacts sans seuil, sans critère pour les traiter (ftr-005#d1, cap-nfr) `[hypothèse]`.
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : non
