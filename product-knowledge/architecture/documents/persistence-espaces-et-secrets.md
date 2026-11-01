# Persistance des espaces et chiffrement partagé

Contrat interne préparé pour sty-089, sty-091, sty-055 et ftr-015. Il applique adr-018 et adr-019 ; il ne déclenche ni le profil complet d'adr-025 ni l'hébergement partagé. Les noms de ports et les formes ci-dessous sont des [hypothèse] d'interface à relire avant construction, pas des composants déjà livrés.

## Écrivains et activation

Le service des espaces est le seul écrivain de la collection `spaces`. Les adapters MongoDB ne s'appellent que par ses ports ; le service de conversation ne modifie pas cette collection. Les verrous durables d'espace appartiennent à sa propre collection `space-locks`, écrite par le service de conversation. Aucun artefact ni progression calculée du vault ne se copie dans `spaces` (adr-018).

sty-089 livre la fondation sous une configuration persistante explicite et un contexte de test isolé. Le démarrage local actuel, ses lectures et ses conversations en mémoire ne créent pas de client MongoDB. Le branchement dans le profil complet attend ftr-015 ; aucun profil hybride implicite ne remplace adr-009.

## Contrat du service des espaces

Les types sont indépendants de Spring et de MongoDB. Le trigramme canonique suit le contrat `spaces` : minuscules, expression `^[a-z0-9-]{1,32}$` ; le profil local avec connexion n'autorise que `demo` (adr-005). `vault` et les noms de repositories sont les identifiants du catalogue de la méthode, pas des chemins ou des remotes saisis librement.

| Type | Forme et invariant |
|---|---|
| `SpaceSeed` | `trigram: string`, `vault: string`, `linkedRepositoryNames: string[]` ; noms uniques, ordre conservé |
| `SpaceSnapshot` | les champs de `SpaceSeed` et `revision: int64` positif ou nul ; copie immuable |
| `SpaceFailure` | `not-found`, `binding-conflict`, `version-conflict`, `storage-unavailable`, `invalid-input` ; aucun URI, mot de passe ou corps MongoDB exposé |

| Opération | Entrée | Résultat et atomicité |
|---|---|---|
| `ensureSpace` | `SpaceSeed` | crée avec `revision = 0` si absent ; sinon rend l'état existant sans réinitialiser repositories, credentials ou guide ; un autre vault pour le même trigramme donne `binding-conflict` |
| `findSpace` | trigramme canonique | snapshot présent ou absence explicite ; une panne de base n'est jamais une absence |
| `replaceLinkedRepositories` | trigramme, `expectedRevision: int64`, noms du catalogue | compare et écrit atomiquement ; succès : nouvelle liste et révision précédente + 1 ; version périmée : `version-conflict`, aucun champ changé |

L'identifiant MongoDB de l'espace est son trigramme (`_id`), garantissant l'unicité même entre deux instances. Les mises à jour conditionnent leur écriture sur `_id` et `revision` et ne remplacent que les champs qu'elles possèdent. Une course de création relit le gagnant ; elle ne remet jamais l'état à zéro. Une réponse d'écriture incertaine n'est pas annoncée réussie. Les lectures et écritures ont un délai configuré fini ; l'expiration rend `storage-unavailable`.

Les futurs champs chiffrés des jetons et les choix de guide passent par de nouvelles opérations du même service et la même révision. Un remplacement des repositories ne les efface pas. L'`ETag` des jetons représente cette révision d'agrégat : une autre mutation de l'espace peut donc imposer de relire avant la saisie, sans perte de données.

## Contrat de SecretCipherPort

Ce port partagé est livré par sty-091 et consommé par les credentials de sty-055 et le service des conversations de ftr-015 ; chaque service conserve son propre droit d'écriture. Le backend seul possède les clés. La version de Java et de Spring Boot reste celle du code existant (Java 21, Spring Boot 3.5.3, exception adr-002), sans imposer une mise à niveau pour cette fondation.

| Type ou opération | Contrat |
|---|---|
| `CipherEnvelope` | `formatVersion: 1`, `keyId: string`, `nonce: bytes[12]`, `ciphertext: bytes` comprenant le tag GCM de 16 octets à la fin ; sérialisation des octets en base64 standard |
| `CipherContext` | chaîne UTF-8 non vide identifiant le propriétaire et l'usage ; employée comme données additionnelles authentifiées, jamais comme secret |
| `encrypt` | `(plaintext: bytes, context: CipherContext) → CipherEnvelope` ; AES-256-GCM, nouvelle valeur de nonce à chaque chiffrement, clé active connue |
| `decrypt` | `(envelope: CipherEnvelope, context: CipherContext) → plaintext: bytes` ; sélection par `keyId`, contrôle du tag et du contexte avant toute restitution |
| `reencrypt` | `(envelope, context) → CipherEnvelope` ; déchiffre avec l'ancienne clé puis chiffre avec la clé active ; ne modifie pas le stockage lui-même |

Le contexte est une sérialisation JSON canonique d'un tableau de chaînes : `["space", trigram, "gitlab-vault"]`, `["space", trigram, "gitlab-code"]`, `["conversation", conversationId, "message", messageId]`, `["conversation", conversationId, "pod-secret"]` ou `["session", sessionId, "github-token"]`. Cette dernière forme protège uniquement le jeton de la session en mémoire, sans le persister (ftr-007#d28). Il n'est jamais déduit du chiffré ; le service appelant le construit à partir de l'objet autorisé. Cette liaison interdit de déplacer un chiffré vers un autre espace, message ou usage.

Les octets de contexte sont UTF-8, sans espace entre éléments ni normalisation Unicode. Les guillemets et antislashs sont échappés ; retour arrière, tabulation, saut de ligne, saut de page et retour chariot utilisent les échappements JSON courts. Les autres caractères de contrôle utilisent `\u00xx` avec chiffres hexadécimaux minuscules. La barre oblique et les caractères non ASCII restent littéraux. Un surrogate isolé, un identifiant vide ou blanc, ou un identifiant dépassant 1024 octets UTF-8 est refusé avant le chiffrement. Le trigramme conserve sa forme canonique déjà définie pour les espaces. Le contexte se construit seulement par les cinq formes typées ci-dessus, jamais par un tableau fourni dans une enveloppe.

La représentation base64 est standard, avec padding canonique, sans espace ni alphabet URL ; une forme non canonique est refusée. Le texte clair est limité à 16 Mio, le contenu chiffré à cette taille plus 16 octets et l'identifiant de clé à 128 caractères ASCII (`[A-Za-z0-9._-]+`). Les tailles encodées sont bornées avant décodage et copie. Une enveloppe typée ne lit aucun objet JSON : le consommateur qui lit un document doit en refuser les champs dupliqués et les versions inconnues avant de construire cette enveloppe.

Le chargement explicite des clés lit uniquement `AGF_STUDIO_CIPHER_ACTIVE_KEY_ID` et `AGF_STUDIO_CIPHER_KEYS` dans l'environnement transmis par le consommateur. Le second champ est un objet JSON strict associant identifiant et clé base64 de 32 octets ; les doublons, autres types, champs vides, plus de 32 clés ou plus de 64 Kio sont refusés. Ce chargement ne crée aucun bean par défaut, n'écrit aucun fichier et n'a pas de clé de repli. Les erreurs sont typées, à message fixe et sans cause contenant les entrées. [hypothèse] Précisions techniques de format relues pour sty-091 ; la décision de validation du ticket porte leur acceptation.

Une clé inconnue, une enveloppe non reconnue, une taille invalide, un tag altéré ou un contexte différent donnent un échec typé sans texte clair partiel et sans journal contenant les entrées. L'appelant garde l'enveloppe d'origine : aucun remplacement par une valeur vide. Un jeton indéchiffrable est présenté comme tel ; un message indéchiffrable n'est pas un message vide. La rotation conserve les anciennes clés jusqu'à confirmation du rechiffrement de leurs données ; une erreur de rotation laisse la donnée ancienne intacte.

La convention de contexte et le tag de 128 bits sont des [hypothèse] de contrat à valider ensemble ; elles précisent le mode AEAD d'adr-019 sans modifier ses règles de propriétaire ou de rotation. Standard relu : `ck:7-securite#7-2-cryptographie/chiffrement-symetrique-aes-gcm-256-obligatoire@1fa9067` [document]. Persistance : `ck:3-developpement-backend-java#3-1-stack-technique@636d758` [document], avec l'exception de pile adr-002.

## Preuves attendues

sty-089 utilise une vraie MongoDB isolée : recréation du service après écriture, créations concurrentes, deux écritures sur une même révision, isolation de deux trigrammes, base indisponible et démarrage local sans MongoDB. Le builder épingle la version du serveur testée et la version du driver résolue par le BOM existant ; aucune compatibilité de version n'est affirmée sans ce résultat.

sty-091 prouve chiffrement authentifié, rejet d'un autre contexte, rotation sans perte et absence de secrets dans les erreurs, journaux et représentations textuelles. sty-055 prouve ensuite son emploi effectif pour le stockage et les réponses de credentials. Le service de conversation réutilise exactement ces formes pour ses messages et son secret de pod ; ses opérations, leases et reprises appartiennent à ftr-015.
