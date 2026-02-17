# Conception du Projet - Architecture et Choix Techniques

**Auteur** : Modou Diagne  
**Date** : Février 2026  
**Projet** : Système Réparti - Plateforme E-commerce

---

## 1. Schéma de l'Architecture Cible

### 1.1 Architecture Globale

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         UTILISATEUR FINAL                                │
│                      (Navigateur Web)                                    │
└────────────────────────────┬────────────────────────────────────────────┘
                            │ HTTPS/HTTP
                            ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                         FRONTEND (React + Nginx)                        │
│  ┌──────────────────────────────────────────────────────────────────┐  │
│  │  Container Docker                                                 │  │
│  │  ┌────────────────┐  ┌────────────────────────────────────────┐  │  │
│  │  │   React App    │  │         Nginx (Reverse Proxy)          │  │  │
│  │  │   - Components  │  │  - Sert fichiers statiques              │  │  │
│  │  │   - Services    │  │  - Proxy /api → Backend                │  │  │
│  │  └────────────────┘  └────────────────────────────────────────┘  │  │
│  └──────────────────────────────────────────────────────────────────┘  │
│  Port: 80 (interne) / 3080 (externe)                                    │
└────────────────────────────┬────────────────────────────────────────────┘
                             │ /api/*
                             ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                    BACKEND (Django REST Framework)                       │
│  ┌──────────────────────────────────────────────────────────────────┐  │
│  │  Container Docker                                                 │  │
│  │  ┌────────────────────────────────────────────────────────────┐  │  │
│  │  │  Django + Gunicorn                                          │  │  │
│  │  │  - API REST (/api/produits/, /api/utilisateurs/)           │  │  │
│  │  │  - Serializers, ViewSets                                    │  │  │
│  │  │  - CORS configuré                                            │  │  │
│  │  └────────────────────────────────────────────────────────────┘  │  │
│  └──────────────────────────────────────────────────────────────────┘  │
│  Port: 8000                                                             │
└────────────────────────────┬────────────────────────────────────────────┘
                             │ SQL
                             ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                    BASE DE DONNÉES (PostgreSQL)                          │
│  ┌──────────────────────────────────────────────────────────────────┐  │
│  │  Container Docker                                                 │  │
│  │  ┌────────────────────────────────────────────────────────────┐  │  │
│  │  │  PostgreSQL 15                                              │  │  │
│  │  │  - Tables: Utilisateur, Produit, Catégorie                 │  │  │
│  │  │  - Volume persistant (/var/lib/postgresql/data)            │  │  │
│  │  └────────────────────────────────────────────────────────────┘  │  │
│  └──────────────────────────────────────────────────────────────────┘  │
│  Port: 5432                                                             │
└─────────────────────────────────────────────────────────────────────────┘
```

### 1.2 Architecture Kubernetes (Déploiement Production)

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        CLUSTER KUBERNETES                                │
│                         (Minikube / kubeadm)                             │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
        ┌──────────────────────────┼──────────────────────────┐
        │                          │                          │
        ▼                          ▼                          ▼
┌───────────────┐        ┌───────────────┐        ┌───────────────┐
│   Namespace   │        │   Namespace   │        │   Namespace   │
│ projet-devops │        │   kube-system │        │     default   │
└───────────────┘        └───────────────┘        └───────────────┘
        │
        ├─── ConfigMap (app-config)
        ├─── Secret (app-secrets)
        │
        ├───┐
        │   ├─── Deployment: frontend (2 répliques)
        │   │    └─── Service: frontend (ClusterIP)
        │   │
        │   ├─── Deployment: backend (2 répliques)
        │   │    └─── Service: backend (ClusterIP)
        │   │
        │   └─── Deployment: postgres (1 réplique)
        │        ├─── Service: postgres (ClusterIP)
        │        └─── PVC: postgres-data (persistance)
        │
        └─── Ingress (optionnel pour exposition externe)
```

### 1.3 Pipeline CI/CD Jenkins

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         PIPELINE CI/CD                                  │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
        ┌──────────────────────────┼──────────────────────────┐
        │                          │                          │
        ▼                          ▼                          ▼
┌───────────────┐        ┌───────────────┐        ┌───────────────┐
│   1. CHECKOUT │        │  2. LINT/TEST  │        │  3. BUILD     │
│   (Git)       │───────▶│   (Code Quality)│───────▶│   (Docker)    │
└───────────────┘        └───────────────┘        └───────────────┘
                                                           │
        ┌──────────────────────────────────────────────────┘
        │
        ▼
┌───────────────┐        ┌───────────────┐
│  4. PUSH      │        │  5. DEPLOY     │
│  (Docker Hub) │───────▶│   (Kubernetes)│
└───────────────┘        └───────────────┘
```

---

## 2. Explication des Choix Techniques

### 2.1 Frontend : React

**Choix** : React avec Vite

**Justification** :
- ✅ **Popularité** : Framework le plus utilisé (grande communauté, nombreux tutoriels)
- ✅ **Composants réutilisables** : Architecture modulaire facilitant la maintenance
- ✅ **Performance** : Virtual DOM pour des rendus optimisés
- ✅ **Écosystème riche** : Nombreuses bibliothèques (axios, react-router, etc.)
- ✅ **Vite** : Build tool moderne, plus rapide que Create React App

**Alternatives considérées** :
- Angular : Trop complexe pour un projet de cette taille
- Vue.js : Moins de ressources d'apprentissage disponibles

**Communication avec le backend** :
- **Protocole** : HTTP/HTTPS REST
- **Format** : JSON
- **Bibliothèque** : Axios pour les requêtes API
- **CORS** : Configuré côté Django pour autoriser les requêtes cross-origin

---

### 2.2 Backend : Django REST Framework

**Choix** : Django + Django REST Framework

**Justification** :
- ✅ **Maturité** : Framework Python robuste et éprouvé
- ✅ **ORM intégré** : Gestion simplifiée de la base de données
- ✅ **Sécurité** : Protection CSRF, XSS, SQL injection intégrées
- ✅ **Admin interface** : Interface d'administration automatique (`/admin`)
- ✅ **REST Framework** : Création d'API REST rapide avec ViewSets et Serializers
- ✅ **Migrations** : Gestion automatique des changements de schéma BDD

**Alternatives considérées** :
- Flask : Plus léger mais nécessite plus de configuration manuelle
- FastAPI : Moderne mais moins de ressources pédagogiques

**Architecture API** :
- **Style** : RESTful (GET, POST, PUT, DELETE)
- **Endpoints** :
  - `/api/produits/` : CRUD des produits
  - `/api/utilisateurs/` : Gestion des utilisateurs
  - `/api/health/` : Vérification de santé
- **Authentification** : Permissions AllowAny (à améliorer en production)

---

### 2.3 Base de Données : PostgreSQL

**Choix** : PostgreSQL 15

**Justification** :
- ✅ **Open Source** : Gratuit et libre
- ✅ **Robustesse** : Base de données relationnelle fiable et performante
- ✅ **ACID** : Garantit l'intégrité des données
- ✅ **Scalabilité** : Supporte de grandes quantités de données
- ✅ **Compatibilité Django** : Support natif via `psycopg2`
- ✅ **Fonctionnalités avancées** : JSON, Full-text search, etc.

**Alternatives considérées** :
- MySQL : Moins de fonctionnalités avancées
- SQLite : Trop limité pour la production
- MongoDB : Base NoSQL, pas adaptée pour des données relationnelles

**Modèles de données** :
- **Utilisateur** : Nom, email, mot de passe (hashé)
- **Produit** : Nom, description, prix, stock, catégorie
- **Catégorie** : Nom, description

**Persistance** :
- **Docker** : Volume nommé `postgres_data`
- **Kubernetes** : PersistentVolumeClaim (PVC) pour la persistance

---

### 2.4 Conteneurisation : Docker

**Choix** : Docker avec Docker Compose

**Justification** :
- ✅ **Portabilité** : "Ça marche sur ma machine" → "Ça marche partout"
- ✅ **Isolation** : Chaque service dans son propre conteneur
- ✅ **Reproductibilité** : Même environnement dev/staging/prod
- ✅ **Docker Compose** : Orchestration simple pour développement local
- ✅ **Multi-stage builds** : Images optimisées (taille réduite)

**Stratégie de build** :
- **Frontend** : Build multi-stage (Node.js pour build → Nginx pour servir)
- **Backend** : Build multi-stage (Python pour build → Runtime minimal)

**Réseaux Docker** :
- **Réseau bridge** : Communication entre conteneurs par nom de service
- **Exemple** : `backend` peut accéder à `db` via `http://db:5432`

---

### 2.5 Orchestration : Kubernetes

**Choix** : Kubernetes (Minikube pour développement)

**Justification** :
- ✅ **Standard industriel** : Utilisé par Google, Amazon, Microsoft
- ✅ **Scalabilité** : Montée en charge automatique (Horizontal Pod Autoscaler)
- ✅ **Haute disponibilité** : Plusieurs répliques, auto-healing
- ✅ **Gestion des secrets** : ConfigMap et Secret pour la configuration
- ✅ **Rolling updates** : Mises à jour sans interruption de service
- ✅ **Portabilité** : Fonctionne sur cloud (AWS, GCP, Azure) ou on-premise

**Alternatives considérées** :
- Docker Swarm : Plus simple mais moins de fonctionnalités
- Nomad : Moins populaire, moins de ressources

**Ressources Kubernetes utilisées** :
- **Deployment** : Gère le cycle de vie des pods
- **Service** : Expose les pods (ClusterIP pour communication interne)
- **PVC** : Stockage persistant pour PostgreSQL
- **ConfigMap** : Configuration non-sensible
- **Secret** : Mots de passe et clés secrètes (encodées en base64)

**Minikube vs Production** :
- **Développement** : Minikube (cluster local à 1 nœud)
- **Production** : kubeadm, EKS (AWS), GKE (Google), AKS (Azure)

---

### 2.6 Automatisation : Ansible

**Choix** : Ansible

**Justification** :
- ✅ **Agentless** : Pas besoin d'installer un agent sur les machines cibles
- ✅ **Idempotence** : Exécution multiple = même résultat
- ✅ **YAML** : Configuration déclarative facile à lire
- ✅ **Modules** : Nombreux modules pour Docker, Kubernetes, etc.
- ✅ **Rôles** : Réutilisabilité et organisation modulaire

**Playbook créé** :
- **Rôle Docker** : Installation de Docker et Docker Compose
- **Rôle Kubernetes** : Installation de kubectl et Minikube
- **Rôle Jenkins** : Installation de Jenkins via Docker

**Alternatives considérées** :
- Terraform : Plus orienté infrastructure cloud
- Puppet/Chef : Nécessitent des agents

---

### 2.7 CI/CD : Jenkins

**Choix** : Jenkins avec Pipeline (Jenkinsfile)

**Justification** :
- ✅ **Open Source** : Gratuit et largement utilisé
- ✅ **Pipeline as Code** : Jenkinsfile versionné avec le code
- ✅ **Plugins** : Écosystème riche (Docker, Kubernetes, Git)
- ✅ **Flexibilité** : Pipeline déclaratif ou scripté
- ✅ **Intégration** : Compatible avec Git, Docker Hub, Kubernetes

**Pipeline créé** :
1. **Checkout** : Récupération du code depuis Git
2. **Lint/Test** : Vérification de la qualité du code
3. **Build** : Construction des images Docker
4. **Push** : Envoi sur Docker Hub
5. **Deploy** : Déploiement automatique sur Kubernetes

**Alternatives considérées** :
- GitLab CI : Intégré à GitLab, moins flexible
- GitHub Actions : Spécifique à GitHub
- CircleCI : Service cloud payant

---

## 3. Communication entre Services

### 3.1 Frontend ↔ Backend

**Protocole** : HTTP/HTTPS REST  
**Format** : JSON  
**Bibliothèque** : Axios (côté React)  
**CORS** : Configuré dans Django (`django-cors-headers`)

**Exemple de requête** :
```javascript
// Frontend
GET http://localhost:8000/api/produits/
Response: { "id": 1, "nom": "Produit", "prix": 99.99 }
```

### 3.2 Backend ↔ Base de Données

**Protocole** : PostgreSQL (TCP/IP)  
**ORM** : Django ORM  
**Connexion** : Via `DATABASE_URL` ou paramètres séparés

**Exemple** :
```python
# Backend Django
produits = Produit.objects.all()
# Génère automatiquement : SELECT * FROM produits;
```

### 3.3 Services Docker

**Réseau** : Docker bridge network  
**Découverte** : Par nom de service (DNS interne Docker)

**Exemple** :
- Backend accède à PostgreSQL via : `postgres://projet_user:password@db:5432/projet_db`
- Frontend (Nginx) proxy vers backend : `proxy_pass http://backend:8000;`

### 3.4 Services Kubernetes

**Réseau** : ClusterIP (interne au cluster)  
**Découverte** : Par nom de service + namespace

**Exemple** :
- Backend accède à PostgreSQL via : `postgres.projet-devops.svc.cluster.local:5432`
- Ou simplement : `postgres` (si même namespace)

---

## 4. Sécurité

### 4.1 Mesures Implémentées

- ✅ **Secrets Kubernetes** : Mots de passe encodés en base64 (à améliorer avec Vault)
- ✅ **CORS** : Restriction des origines autorisées
- ✅ **Variables d'environnement** : Secrets dans `.env` (non versionné)
- ✅ **Health checks** : Détection des pods défaillants
- ✅ **Resource limits** : Limitation CPU/mémoire pour éviter le DoS

### 4.2 Améliorations Recommandées (Production)

- 🔒 **HTTPS** : Certificats SSL/TLS (Let's Encrypt)
- 🔒 **Authentification** : JWT tokens pour l'API
- 🔒 **Vault** : Gestion centralisée des secrets
- 🔒 **Network Policies** : Isolation réseau entre namespaces
- 🔒 **Scan de vulnérabilités** : Trivy, Snyk pour les images Docker

---

## 5. Scalabilité et Performance

### 5.1 Stratégies de Scalabilité

**Horizontal Scaling** :
- Frontend : 2 répliques (peut être augmenté)
- Backend : 2 répliques (peut être augmenté)
- PostgreSQL : 1 réplique (master-slave possible)

**Load Balancing** :
- Kubernetes Service : Distribution automatique du trafic entre pods
- Nginx : Reverse proxy côté frontend

### 5.2 Optimisations

- **Multi-stage builds** : Images Docker optimisées (taille réduite)
- **Caching** : Nginx cache les fichiers statiques
- **Compression** : Gzip activé dans Nginx
- **Resource limits** : Limitation CPU/mémoire pour stabilité

---

## 6. Conclusion

Cette architecture suit les **bonnes pratiques DevOps** :
- ✅ **Microservices** : Services indépendants et déployables séparément
- ✅ **Conteneurisation** : Portabilité et isolation
- ✅ **Orchestration** : Kubernetes pour la gestion automatique
- ✅ **CI/CD** : Automatisation complète du déploiement
- ✅ **Infrastructure as Code** : Ansible pour l'automatisation

**Prochaines étapes** :
- Monitoring (Prometheus, Grafana)
- Logs centralisés (ELK Stack)
- Tests automatisés (unitaires, intégration)
- Documentation API (Swagger)

---

**Document créé le** : Février 2026  
**Version** : 1.0
