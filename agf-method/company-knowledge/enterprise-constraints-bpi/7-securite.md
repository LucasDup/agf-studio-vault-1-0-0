# 7. Sécurité

## 7.1 Architecture Réseau

### Protocoles réseau interdits

| Protocole interdit              | Remplacement obligatoire      |
|---------------------------------|-------------------------------|
| HTTP (clair)                    | **HTTPS / TLS**               |
| FTP                             | SFTP, FTPS, ou API REST HTTPS |
| Telnet                          | SSH                           |
| Tout protocole sans chiffrement | Équivalent avec TLS           |

### Chiffrement en transit — obligatoire

Toutes les connexions applicatives utilisent TLS, y compris les flux internes :

- Connexions base de données → TLS + vérification du certificat
- Connexions Kafka / RabbitMQ → TLS obligatoire
- Connexions Redis → TLS si données sensibles
- Appels APIs tierces → HTTPS uniquement
- Webhooks émis/reçus → HTTPS uniquement

> ⚠️ Ne **jamais** désactiver la vérification TLS (`trustAllCertificates`, `InsecureSkipVerify`,
> `rejectUnauthorized: false`) même en développement local.

### Authentification inter-services

| Pattern                                   | Statut       |
|-------------------------------------------|--------------|
| mTLS (certificats mutuels)                | ✅ Recommandé |
| Token signé (JWT + signature asymétrique) | ✅ Recommandé |
| API Key rotative via vault                | ✅ Acceptable |
| Basic Auth statique hardcodé              | ❌ Interdit   |

### Principe du moindre privilège

Chaque composant applicatif n'a que les droits strictement nécessaires à son fonctionnement. Pas de comptes DB
superuser/DBA pour les applications.

---

## 7.2 Cryptographie

### Règle absolue (BP-CRYPT-09)

> **Interdit** d'implémenter des algorithmes cryptographiques "maison" ou de modifier des librairies cryptographiques
> standard.

### Chiffrement symétrique : AES-GCM-256 obligatoire

| Statut            | Algorithme       | Mode                                           |
|-------------------|------------------|------------------------------------------------|
| ✅ **Recommandé**  | AES-256          | **GCM**                                        |
| ⚠️ Acceptable     | AES-256          | CCM, EAX, Encrypt-then-MAC                     |
| ❌ **Interdit**    | AES-256          | **CBC, CFB, OFB, CTR** (sans authentification) |
| ❌ **Interdit**    | 3DES, DES, RC4   | —                                              |
| ❌ **Déconseillé** | AES-192, AES-128 | —                                              |

> Les modes sans authentification intégrée (CBC, CTR…) sont **interdits**. Seul le chiffrement authentifié (AEAD) est
> autorisé.

### Chiffrement asymétrique et signatures

| Algorithme      | Taille de clé minimale         | Statut       |
|-----------------|--------------------------------|--------------|
| RSA             | 3072 bits (préférer 4096)      | ✅ Acceptable |
| ECDSA / ECDH    | P-256 minimum (préférer P-384) | ✅ Recommandé |
| RSA < 2048 bits | —                              | ❌ Interdit   |
| DSA             | —                              | ❌ Interdit   |

### Hachage

| Algorithme                | Statut                                        |
|---------------------------|-----------------------------------------------|
| SHA-256, SHA-384, SHA-512 | ✅ Autorisé                                    |
| SHA3-256, SHA3-512        | ✅ Autorisé                                    |
| SHA-1                     | ❌ Interdit pour les nouvelles implémentations |
| MD5                       | ❌ Interdit                                    |

### Mots de passe

Utiliser **exclusivement** Argon2id, bcrypt, ou PBKDF2 pour le stockage de mots de passe. Jamais SHA-256 ou SHA-512
seuls (sans sel et sans itérations).

### Génération de nombres aléatoires

Utiliser **exclusivement** des générateurs cryptographiquement sûrs :

- Java : `SecureRandom`
- TypeScript/Node.js : `crypto.randomBytes`

Jamais `Math.random()` pour des usages cryptographiques.

---

## 7.3 Chiffrement des Données en Base

### Approche recommandée : chiffrement côté client (CSE)

Les données sont chiffrées **dans le code applicatif avant** d'être envoyées à la base de données.

Si cette approche CSE est retenue, les exigences OPS/DBA suivantes ne sont **plus obligatoires** :

- Chiffrement disque (DATA-06)
- Chiffrement colonnes SGBD (DATA-09)
- Chiffrement avant sauvegarde (DATA-13)

### Impact sur les requêtes SQL — analyse obligatoire avant de coder

| Type de requête SQL      | Chiffrement classique | Tokenisation     |
|--------------------------|-----------------------|------------------|
| `WHERE col = 'valeur'`   | ✅ OK                  | ✅ OK             |
| `WHERE col LIKE '%@%.%'` | ❌ **Impossible**      | ✅ OK             |
| `WHERE col LIKE 'john%'` | ❌ **Impossible**      | ❌ **Impossible** |
| `IN (...)`               | ❌ **Impossible**      | ❌ **Impossible** |
| `BETWEEN`                | ❌ **Impossible**      | ❌ **Impossible** |
| `ORDER BY col`           | ❌ **Impossible**      | ❌ **Impossible** |

> Si des requêtes `LIKE`, `BETWEEN`, ou `ORDER BY` sont nécessaires sur un champ, utiliser la **tokenisation** (format
> préservé) ou repenser le modèle de données.

### Connexion BDD — TLS obligatoire

Voir [Architecture Réseau](#71-architecture-rseau). Toute connexion applicative à une BDD doit utiliser TLS avec
vérification du certificat.

---

## 7.4 Sécurité Backend Java

### Gestion des secrets

- **Jamais** de valeur sensible dans les fichiers de configuration commités
- Un secret commité — même une seconde — doit être considéré comme compromis et révoqué immédiatement
- Toutes les valeurs sensibles via `${ENV_VAR}` ou Spring Cloud Config / Vault
- `application-prod.yml` dans `.gitignore`

### Validation des entrées

- Utiliser **Jakarta Bean Validation** (`@Valid`) sur tous les objets reçus en entrée de controller
- Ne jamais faire confiance au contenu d'une requête HTTP sans validation préalable

### Prévention des injections

- Toujours utiliser des **requêtes paramétrées** — jamais de concaténation de chaînes dans les requêtes SQL
- Utiliser les API Spring Data ou JPA Criteria — jamais de JPQL/SQL construit par concaténation

### Sécurité HTTP (en-têtes obligatoires)

```
Content-Security-Policy: default-src 'self'
X-Content-Type-Options: nosniff
X-Frame-Options: DENY
Strict-Transport-Security: max-age=31536000; includeSubDomains
Cache-Control: no-store (pour les réponses avec données sensibles)
```

---

## 7.5 Sécurité Frontend TypeScript

### Gestion des secrets

- **Jamais** de clé API, token ou mot de passe en dur dans le code
- Secrets sensibles sans préfixe `NEXT_PUBLIC_` (ne pas exposer au navigateur)
- Fichiers `.env*` dans le `.gitignore`

### Validation des entrées

- Utiliser **Zod** pour valider toutes les données à la frontière du système (API routes, Server Actions, formulaires)
- Valider les uploads : taille max, types MIME autorisés, extensions autorisées

### Prévention XSS

- Ne jamais utiliser `innerHTML`, `dangerouslySetInnerHTML`, ou `document.write` avec du contenu utilisateur
- Pour afficher du HTML utilisateur, utiliser une librairie de sanitisation (DOMPurify)
- Utiliser les fonctions d'échappement fournies par le framework

### Stockage des tokens côté client

- Ne **jamais** stocker de tokens dans `localStorage` (vulnérable au XSS)
- Préférer les cookies `httpOnly` + `Secure` + `SameSite=Strict`
- Si stockage en mémoire obligatoire : durée de vie limitée à la session navigateur

---

## 7.6 OIDC / OAuth2

### Flow OIDC autorisé

**Seul le flow Authorization Code est autorisé chez Bpifrance** (R1 — Obligatoire).

| Flow                                       | Statut            |
|--------------------------------------------|-------------------|
| Authorization Code Flow                    | ✅ **Obligatoire** |
| Authorization Code + PKCE                  | ✅ **Obligatoire** |
| Implicit Flow                              | ❌ **Interdit**    |
| Resource Owner Password Credentials (ROPC) | ❌ **Interdit**    |

Toutes les communications doivent utiliser **HTTPS/TLS** (R3 — Obligatoire).

### Endpoints MyLogin (Provider BPI)

- **Well-Known** : `https://mylogin.web.bpifrance.fr/am/oauth2/.well-known/openid-configuration`
- **Token endpoint** : `https://mylogin.web.bpifrance.fr:443/am/oauth2/access_token`
- **Authorize endpoint** : `https://mylogin.web.bpifrance.fr:443/am/oauth2/authorize`
- **Issuer (`iss`)** : `https://mylogin.web.bpifrance.fr:443/am/oauth2`

### PKCE — Obligatoire

- **Algorithme `S256` uniquement** — l'algorithme `plain` est **proscrit** (RBPI2)
- Le `code_verifier` doit être **généré aléatoirement** avec un générateur cryptographique (entropie 43–128 caractères
  ASCII imprimables) (RBPI3)
- **Ne jamais réutiliser** un `code_verifier` pour plusieurs demandes d'authentification
- Le stockage du `code_verifier` doit être **sécurisé** (RBPI4)

### Validation des tokens

- Vérifier la **signature** du JWT avec la clé publique de l'IDP
- Vérifier les claims : `iss`, `aud`, `exp`, `iat`, `nonce`
- Rejeter les tokens expirés sans exception

### Durées de vie

Respecter les durées de vie définies par la doctrine SSI Bpifrance. Contact SSI pour toute dérogation :
`ssi-projet@bpifrance.fr`.

---

## 7.7 Journalisation Sécurité

### Ce qu'il faut journaliser (Java et TypeScript)

- **AUTH_SUCCESS** — niveau `INFO` : subject, client_id, acr
- **AUTH_FAILURE** — niveau `WARN` : client_id, code d'erreur
- **TOKEN_VALIDATION_FAILURE** — niveau `WARN` : client_id, message d'erreur
- Métadonnées non sensibles sur un token : subject, expiration

### Ce qu'il ne faut JAMAIS journaliser

> ⚠️ Un token journalisé par erreur est une **fuite de credential**.

Ne jamais inclure dans les logs (quelle que soit la verbosité DEBUG/TRACE/INFO/WARN/ERROR) :

- `access_token`
- `refresh_token`
- `id_token`
- `client_secret`
- Valeur brute du `nonce`
- Tout autre secret ou credential
- Objet `user` complet (qui expose les tokens)

