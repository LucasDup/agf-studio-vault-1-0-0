---
id: ftr-004
type: feature
title: Le front résiste aux erreurs
status: dropped
template_version: 4
kpis: []
depends_on: []
---

# ftr-004 · Le front résiste aux erreurs

## Pourquoi

Les revues de code ont relevé des défauts réels de l'interface, jugés non bloquants : l'export forensique et le téléchargement d'un blob n'ont aucun message d'erreur en cas d'échec, le nom d'un fichier non ASCII est mal extrait, et le panneau du guide par rôle code ses tailles en dur au lieu de lire les tokens de design [document] (opp-003).
L'Auditeur ne doit pas rester devant un bouton « Exporter pour audit » qui échoue sans le dire, alors que l'export est la preuve qu'il emporte hors du système.
Ce durcissement est le dernier de la série, sans échéance réglementaire : il ne dépend d'aucune autre feature et se livre quand les trois premières le permettent.

## Résultat attendu

Un Auditeur dont l'export forensique échoue, à n'importe quelle étape, le sait par un message et peut relancer l'export ; un fichier téléchargé porte le nom que le serveur lui donne, accents compris ; le panneau du guide par rôle suit les tokens de design du projet.
Aucun KPI n'existe encore dans le vault (`prd#q1`) : l'effet se décide par la démonstration de chaque comportement.

## Périmètre

**Dans le périmètre**

- L'échec de la demande d'export, du téléchargement de l'archive ou de la remise du fichier par le navigateur affiche un message d'erreur à l'Auditeur et rend l'action d'export de nouveau disponible.
- Le nom proposé pour un fichier téléchargé est celui du paramètre `filename*` de l'en-tête `Content-Disposition` quand il est présent et valide.
- Le panneau du guide par rôle prend sa taille de police, sa hauteur de ligne, ses espacements et ses décalages de positionnement dans les tokens de design.

**Hors périmètre**

- Le message de limite d'export atteinte, déjà affiché, n'est pas modifié.
- Les noms de fichier produits par le back end : seul le choix du nom affiché par l'interface est concerné.
- La largeur, la hauteur maximale et l'ombre du panneau du guide par rôle, tant qu'aucun token ne correspond à leurs valeurs.
- Le détail de la rupture de chaîne dans la modale d'alerte, le rendu du défilement virtuel, le bandeau « dépôt Git source inaccessible » et l'accès public à la page légale : autres demandes de l'opportunity, non regroupées ici.

**Contraintes**

- Le message de réussite n'apparaît jamais après un échec, quelle que soit l'étape qui échoue.
- Une valeur de style du panneau du guide par rôle vient d'un token de design : un token redéfini modifie l'affichage sans autre intervention.

## Évolutions de contrat

Aucune.

## Terminé quand

1. Quand le back end répond par une erreur 500 à la demande d'export, l'Auditeur lit « Échec de l'export forensique. », ne voit pas le message de réussite et retrouve le bouton « Exporter pour audit » actif (req-012#ac1).
2. Quand la connexion est coupée pendant le téléchargement de l'archive, l'Auditeur lit « Échec du téléchargement de l'archive forensique. », sans message de réussite, et le bouton redevient actif (req-012#ac2).
3. Quand le téléchargement répond 200 sans contenu, ou que le navigateur ne peut pas remettre le fichier, le même message d'échec s'affiche, aucun fichier n'est proposé dans le premier cas, et le bouton redevient actif dans le second (req-012#ac3, req-012#ac4).
4. Un en-tête `Content-Disposition` portant `filename*=UTF-8''rapport%20d%C3%A9finitif.zip`, seul ou accompagné de `filename`, propose le nom « rapport définitif.zip » (req-013#ac1, req-013#ac2).
5. Un nom ASCII seul est conservé, et un `filename*` invalide retombe sur le nom par défaut du composant, « forensic-export-p1.zip » (req-013#ac3, req-013#ac4).
6. Avec les tokens de typographie et d'espacement redéfinis dans une page de test, le panneau du guide par rôle affiche un titre de 20 px, un texte de 15 px, un remplissage de 30 px et des écarts de 20 px et 70 px avec le bouton d'aide (req-014#ac1, req-014#ac2, req-014#ac3, req-014#ac4).

## Hypothèses

- Le téléchargement de l'export forensique et celui des autres fichiers passent par le même composant de téléchargement, de sorte que le nom `filename*` vaut pour les deux [hypothèse].

## Décisions

- **d1** · 2026-10-20 · Revue cas limites de la feature et de ses requirements req-012 à req-014 : verdict global excellent, aucun constat critique ni élevé ; 6 constats moyens ou faibles, dont 1 reporté en question ouverte (q1).
  - Raison : Revue cas limites (edge-case-hunter) menée en exécution headless, sans sous-agent. Dimension revue cas limites : correcte. Constats : [edge-case-hunter] moyenne · export en cours ou sans réponse (req-012) — un second clic pendant l'export, ou une demande qui ne répond jamais, n'a pas de critère ; reporté en q1. [edge-case-hunter] moyenne · valeurs sans redéfinition (req-014) — aucun critère ne vérifie que les valeurs par défaut des tokens redonnent l'affichage actuel (18 px, 14 px), ni le comportement d'un token absent. [edge-case-hunter] moyenne · nom décodé dangereux ou vide (req-013) — un `filename*` qui décode en nom vide ou avec des séparateurs de chemin n'est pas traité (ac4 ne couvre que l'encodage invalide). [edge-case-hunter] faible · jeu de caractères (req-013) — un `filename*` en ISO-8859-1 ou avec étiquette de langue n'est pas couvert. [edge-case-hunter] faible · erreur de session (req-012) — une réponse 401 ou 403 à la demande d'export reçoit-elle le même message que l'erreur 500 ? [edge-case-hunter] faible · limite d'export atteinte (req-012) — la précédence entre ce message déjà affiché et le nouveau message d'échec n'est pas dite. Aucune correction appliquée : les requirements relèvent de agf-capability.
  - Décidé par : exécution headless
- **d2** · 2026-10-20 · Feature abandonnée le 2026-10-20 : le produit est réorienté en agf-studio, une interface de lecture des vaults agf-method ; la chaîne de preuve de BMAD-IHM sort de la direction du produit.
  - Raison : Décision du product owner d'agf-studio, voir inbox/cadrage-agf-studio-2026-10-20.md, section 2, point 4.
  - Décidé par : coordinateur
- **d3** · 2026-10-20 · Passage au statut dropped confirmé : Une décision enregistre pourquoi la feature est `dropped`. ; Les requirements que seule cette feature met en œuvre sont retirés par le skill capability.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur

## Questions ouvertes

- **q1** · 2026-10-20 · open · Que fait l'interface quand la demande d'export ne répond jamais, ou quand l'Auditeur clique de nouveau pendant qu'un export est en cours ? req-012 ne couvre que les échecs qui reviennent ; l'action doit-elle être désactivée pendant l'export, et au bout de quel délai la demande est-elle déclarée échouée ?
  - Posée par : exécution headless
  - Responsable : UX designer
  - Bloquante : non
