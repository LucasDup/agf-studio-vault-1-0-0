# 6. Développement Frontend Angular

| Composant             | Version standard                                                                                                                                                              |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Angular**           | **19.x.x**                                                                                                                                                                    |
| **npm**               | Gestionnaire de packages — `package-lock.json` versionné obligatoire                                                                                                          |
| **Design System BPI** | `@bpifrance/propulsion` **8.1.0** — obligatoire pour toute UI BPI ([doc](https://design.prod.bel.cloud.bpifrance.fr/propulsion/8.1.0/?path=/docs/guide-d-installation--docs)) |
| **Auth OIDC**         | `angular-auth-oidc-client` **19.0.x**                                                                                                                                         |
| **TypeScript**        | **5.8.x**                                                                                                                                                                     |
| **Node.js** (CI)      | **24** (agent Jenkins `node24`)                                                                                                                                               |

## 6.1 Configuration Runtime

### Principe : Build Once, Deploy Anywhere

L'application est compilée **une seule fois**. Les variables d'environnement (URLs d'API, identifiants OIDC, feature
flags) vivent dans `public/app-config.json`, servi statiquement et jamais inliné dans le bundle.

Ce fichier est **remplacé au déploiement** par le pipeline CI/CD sans recompilation.

### Fichiers à créer

- `public/app-config.json` — valeurs de développement local (commit autorisé, pas de secrets)
- `public/app-config.template.json` — template CI/CD avec syntaxe `${VAR}` pour `envsubst`

### Règles

- Jamais importé via `import` TypeScript — doit rester dynamique
- Toute nouvelle clé dans `app-config.json` **doit** avoir son placeholder dans `app-config.template.json`
- `provideAppInitializer` garantit le chargement avant le bootstrap Angular

---

## 6.2 Intégration OIDC

### Librairie obligatoire

`angular-auth-oidc-client` pour l'intégration OIDC dans Angular 20+.

### Règles absolues

- `checkAuth()` **jamais** dans un constructeur — toujours dans `ngOnInit`
- `/callback` **jamais** protégé par un guard — c'est le point de retour OIDC
- Pattern `HTTP_INTERCEPTORS` **interdit** — utiliser `withInterceptors([authInterceptor])`
- Intercepteur **fonctionnel** (`HttpInterceptorFn`), pas une classe
- `authority` et `clientId` **jamais hardcodés** — toujours lus depuis `RuntimeConfigService`

### Détection du gestionnaire de paquets

Avant d'installer, vérifier :

- `yarn.lock` → yarn
- `pnpm-lock.yaml` → pnpm
- `package-lock.json` → npm
- Champ `"packageManager"` dans `package.json` → prioritaire sur le lockfile

Ne jamais supposer npm par défaut.

---

## 6.3 Revue de Code Angular

### Processus en 5 passes

1. Architecture & Layering (DDD / Hexagonale)
2. APIs Angular modernes (signals, control flow, `inject()`…)
3. Robustesse TypeScript (strict, null-safety, erreurs)
4. Performance & Change Detection
5. Maintenabilité, tests & nommage

### Labels Conventional Comments pour Angular

| Situation détectée                                     | Label                    |
|--------------------------------------------------------|--------------------------|
| Bug, violation d'architecture bloquante, fuite mémoire | `issue (blocking)`       |
| API Angular legacy, violation de layering              | `issue (blocking)`       |
| Dette technique importante mais non bloquante          | `issue (non-blocking)`   |
| Amélioration substantielle de design ou de pattern     | `suggestion`             |
| Détail cosmétique, nommage, style                      | `nitpick (non-blocking)` |
| Tests absents ou incomplets                            | `todo`                   |
| Ce qui est bien fait                                   | `praise`                 |
| Décision incompréhensible sans contexte                | `question`               |

---
