---
id: sty-098
type: story
title: "Les intentions de conversation et leurs verrous survivent à la recréation du service"
status: draft
template_version: 4
requirements: []
depends_on: [sty-089, sty-091]
role: builder
repositories: [agf-studio-back]
---

# sty-098 · Les intentions de conversation et leurs verrous survivent à la recréation du service

## Description

Cet enabler de livraison rend l'agrégat conversation et ses verrous durables avant le premier pod, sans activer un profil ni recopier un artefact.

## Critères d'acceptation

1. **État et écrivain uniques** (`sty-098#c1`)
   **Étant donné** une vraie base MongoDB isolée contenant conversations et space-locks
   **Quand** le service est recréé après écritures
   **Alors** état, messages chiffrés et intentions sont retrouvés par leur unique service écrivain, sans copie des artefacts

2. **Réservation avant émission** (`sty-098#c2`)
   **Étant donné** deux demandeurs concurrents d'une génération, séquence ou requestId
   **Quand** ils réservent leur intention
   **Alors** un seul CAS gagne ; même contenu retrouve l'intention et autre contenu est refusé, avant tout ordre de pod

3. **Réponse de stockage incertaine** (`sty-098#c3`)
   **Étant donné** une écriture dont la réponse est perdue
   **Quand** le service prépare un envoi
   **Alors** il relit l'intention prouvée ou reste indisponible, sans émettre deux fois ni se replier en mémoire

4. **Secrets et événements** (`sty-098#c4`)
   **Étant donné** des messages marqueurs et un secret de pod
   **Quand** ils sont masqués puis persistés avec événements et résultat terminal
   **Alors** les données concernées sont chiffrées via le port commun et le terminal est durable avant libération du verrou

5. **Reprise du verrou** (`sty-098#c5`)
   **Étant donné** un bail expiré et un ancien propriétaire encore actif
   **Quand** un nouveau propriétaire veut le reprendre
   **Alors** l'expiration seule n'autorise aucun effet ; le jeton de clôture durable exige une preuve de fence avant reprise

## Limites

- Le profil éphémère et ses consommateurs v1 gardent leur comportement ; aucun enabler n'active seul le profil complet.

## Références

- adr-018, adr-019, adr-021, adr-024
- sty-089, sty-091
