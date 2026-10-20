# 8. Outils & Processus

## 8.1 Conventional Comments

### Pourquoi ?

Conventional Comments élimine l'ambiguïté des commentaires de code review en utilisant des **labels explicites** sur le
niveau d'urgence et l'intention.

### Format

```
<label> [decorations]: <subject>

[discussion]
```

### Les 12 labels

| Label        | Usage                                        | Bloquant ?                    |
|--------------|----------------------------------------------|-------------------------------|
| `praise`     | Éloge, met en valeur ce qui est bien fait    | Non                           |
| `nitpick`    | Détail cosmétique ou stylistique             | Non (toujours `non-blocking`) |
| `suggestion` | Proposition d'amélioration non bloquante     | Non                           |
| `issue`      | Problème à corriger                          | Oui (si `blocking`)           |
| `todo`       | Action à réaliser (tests manquants, etc.)    | Variable                      |
| `question`   | Demande de clarification                     | Non                           |
| `thought`    | Idée à creuser ultérieurement                | Non                           |
| `chore`      | Nettoyage trivial (dead code, imports morts) | Non                           |
| `note`       | Information de contexte utile                | Non                           |
| `typo`       | Faute de frappe                              | Non                           |
| `polish`     | Amélioration de la qualité de surface        | Non                           |
| `quibble`    | Désaccord mineur sur un choix de style       | Non                           |

### Décorations

- `(blocking)` — doit être corrigé avant le merge
- `(non-blocking)` — peut être ignoré ou traité ultérieurement
- `(if-minor)` — bloquant seulement si la correction est simple

### Exemples

```
issue (blocking): Fuite mémoire potentielle — subscription sans unsubscribe
suggestion: Extraire ce calcul dans un `computed()`
nitpick (non-blocking): Le nommage `data` manque de précision
praise: Excellent usage de `input.required<T>()` ici
question: Pourquoi utiliser `setTimeout` ici plutôt que `debounceTime` ?
```

---

## 8.2 Outils CI/CD

| Outil                      | Usage                                                                                    |
|----------------------------|------------------------------------------------------------------------------------------|
| **Jenkins**                | Orchestration CI/CD                                                                      |
| **Agent `jdk25`**          | Build Maven + Jib (back Java)                                                            |
| **Agent `node24`**         | Build npm + tests (front Angular)                                                        |
| **Agent `buildah`**        | Build image Docker (front), scan Grype, promote image, deploy Flux                       |
| **GitLab**                 | Source control — `gitlab.laforge.cloud.bpifrance.fr`                                     |
| **Artifactory**            | Registry Docker + dépôts Maven/NPM — `artifactory.laforge.cloud.bpifrance.fr`            |
| **SonarQube**              | Quality gate — credentials `jenkins-user-sonar-laforge`                                  |
| **Grype**                  | Scan CVE images Docker — `.grype.yaml` centralisé (projet GitLab DDO ID `11673`)         |
| **Buildah**                | Build images Docker (pas Docker daemon)                                                  |
| **Flux**                   | GitOps / déploiement Helm                                                                |
| **HashiCorp Vault**        | Gestion des secrets en CI/CD (`withVault(...)`)                                          |
| **Jenkins Shared Library** | `gitlab.laforge.cloud.bpifrance.fr/project/DDO/inno/jenkins-shared-library`              |
| **Renovate**               | Mise à jour automatique des dépendances — `renovate.json` obligatoire dans chaque projet |

---

## 8.3 Pipelines CI/CD

### Pipeline Backend Java

| Étape         | Commande / Outil                                       | Agent     |      Bloquant      |
|---------------|--------------------------------------------------------|-----------|:------------------:|
| Setup         | Lecture `pom.xml` → `artifactId`                       | any       |                    |
| Build & Test  | `mvn clean verify`                                     | `jdk25`   |                    |
| Quality Gate  | `checkSonarQualityGate()`                              | `jdk25`   |         ✅          |
| Build image   | `jib:build` (intégré dans `mvn`)                       | `jdk25`   |                    |
| Scan CVE      | Grype                                                  | `buildah` |         ✅          |
| Promote image | `dockerRepositorySnapshot` → `dockerRepositoryRelease` | `buildah` | *(branche stable)* |
| Deploy GitOps | Flux — `helmrelease.yaml` via `yq`                     | `buildah` |                    |

### Pipeline Frontend Angular

| Étape            | Commande / Outil                             | Agent     |      Bloquant      |
|------------------|----------------------------------------------|-----------|:------------------:|
| Setup            | Lecture `package.json` → `name`              | any       |                    |
| Install          | `npm ci` + `playwright install firefox`      | `node24`  |                    |
| Tests unitaires  | `npm run test:unit` + rapport JUnit          | `node24`  |                    |
| Quality Gate     | `sonar-scanner` + `checkSonarQualityGate()`  | `node24`  |         ✅          |
| Build            | `npm run build`                              | `node24`  |                    |
| Build image      | `buildah bud`                                | `buildah` |                    |
| Scan CVE         | Grype                                        | `buildah` |         ✅          |
| Promote + Deploy | snapshot → release + Flux `helmrelease.yaml` | `buildah` | *(branche stable)* |

---
