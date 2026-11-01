---
id: sty-089
type: story
title: Le profil complet conserve les espaces dans MongoDB par un écrivain unique
status: draft
template_version: 4
requirements: []
depends_on: []
role: builder
repositories: [agf-studio-back]
---

# sty-089 · Le profil complet conserve les espaces dans MongoDB par un écrivain unique

## Description

Story de livraison préalable à sty-055 : le back end dispose de la connexion MongoDB et d'un service unique de persistance des espaces, indispensables au stockage des credentials, sans activer le profil complet ni modifier la phase locale en mémoire.

## Critères d'acceptation

1. **L'espace survit au redémarrage** (`sty-089#c1`)
   **Étant donné** une MongoDB de test et un espace créé par le service des espaces
   **Quand** une nouvelle instance du service relit cet espace
   **Alors** elle retrouve son trigramme, son vault et les repositories liés sans copier les artefacts du vault en base

2. **La création répétée garde un seul espace** (`sty-089#c2`)
   **Étant donné** deux créations concurrentes du même trigramme
   **Quand** elles aboutissent
   **Alors** un seul document espace existe et aucun état existant n'est effacé

3. **Une version périmée ne remplace pas l'état courant** (`sty-089#c3`)
   **Étant donné** deux écritures calculées à partir de la même version d'un espace
   **Quand** la première réussit puis la seconde tente de s'enregistrer
   **Alors** la seconde est refusée sans écraser le résultat de la première

4. **La phase locale actuelle ne requiert pas MongoDB** (`sty-089#c4`)
   **Étant donné** la configuration locale en mémoire existante
   **Quand** l'application démarre sans MongoDB
   **Alors** les lectures et conversations locales gardent leur comportement actuel

5. **Une base indisponible ne produit pas de réussite fictive** (`sty-089#c5`)
   **Étant donné** le service persistant activé et sa base indisponible
   **Quand** une lecture ou une écriture est demandée
   **Alors** elle termine en échec explicite dans son délai configuré
   **Et** aucune valeur de connexion sensible n'est journalisée

## Limites

- Aucun endpoint de credentials ni valeur de token n'est ajouté par cette story ; leur chiffrement appartient à sty-055.
- L'activation du runtime complet dépend de ftr-015 ; cette fondation ne doit pas remplacer le profil local par une variante partiellement persistante.
- Les tests de persistance utilisent une vraie MongoDB isolée, avec recréation du service, et non seulement un double en mémoire.
- L'accord d'hébergement partagé d'architecture#q29 ne bloque pas cette vérification locale.

## Références

- adr-018 — agrégat espace et service unique d'écriture
- adr-025 — entrée en vigueur du profil local complet
- sty-055 — consommateur de cette fondation
- `agf-studio-back:pom.xml` — Spring Boot existant sans connectivité MongoDB
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/local/LocalChat.java` — profil local en mémoire à préserver

