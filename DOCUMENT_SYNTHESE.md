# Document de Synthèse - Projet DevOps

**Titre** : Déploiement d'une Application Web Répartie avec Docker, Kubernetes, Ansible et Jenkins

**Auteur** : Modou Diagne  
**Formation** : Master Systèmes d'Information  
**Date** : Février 2026

---

## Table des Matières

1. [Introduction](#1-introduction)
2. [Architecture et Technologies](#2-architecture-et-technologies)
3. [Screenshots et Logs de Déploiement](#3-screenshots-et-logs-de-déploiement)
4. [Pipeline CI/CD](#4-pipeline-cicd)
5. [Conclusion](#5-conclusion)

---

## 1. Introduction

### 1.1 Contexte du Projet

Ce projet a pour objectif de démontrer la mise en place d'une infrastructure DevOps complète pour une application web répartie. L'application est une plateforme e-commerce simplifiée composée de trois services principaux :

- **Frontend** : Interface utilisateur développée avec React
- **Backend** : API REST développée avec Django REST Framework
- **Base de données** : PostgreSQL pour le stockage des données

### 1.2 Objectifs

Les objectifs pédagogiques de ce projet sont :

1. ✅ Concevoir une architecture de microservices avec des technologies modernes
2. ✅ Conteneuriser une application à l'aide de Docker
3. ✅ Déployer l'application sur un cluster Kubernetes
4. ✅ Automatiser l'installation d'une infrastructure avec Ansible
5. ✅ Mettre en place un pipeline CI/CD complet avec Jenkins

### 1.3 Structure du Projet

Le projet est organisé en plusieurs phases :

- **Phase 1** : Développement de l'application (Frontend + Backend + BDD)
- **Phase 2** : Conteneurisation avec Docker et Docker Compose
- **Phase 3** : Déploiement sur Kubernetes (Minikube)
- **Phase 4** : Automatisation avec Ansible et CI/CD avec Jenkins

---

## 2. Architecture et Technologies

### 2.1 Architecture Globale

L'architecture suit le modèle **microservices** avec trois services indépendants :

```
┌─────────────┐
│  Frontend   │  React + Nginx (Port 3080)
│   (React)   │
└──────┬──────┘
       │ HTTP/REST
       ▼
┌─────────────┐
│   Backend   │  Django + Gunicorn (Port 8000)
│   (Django)  │
└──────┬──────┘
       │ SQL
       ▼
┌─────────────┐
│ PostgreSQL  │  PostgreSQL 15 (Port 5432)
│   (BDD)     │
└─────────────┘
```

### 2.2 Choix Techniques

#### Frontend : React
- **Justification** : Framework moderne, grande communauté, composants réutilisables
- **Build tool** : Vite (plus rapide que Create React App)
- **Communication** : Axios pour les appels API REST

#### Backend : Django REST Framework
- **Justification** : Framework Python mature, ORM intégré, sécurité intégrée
- **API** : RESTful avec ViewSets et Serializers
- **Serveur** : Gunicorn pour la production

#### Base de Données : PostgreSQL
- **Justification** : Open source, robuste, ACID, compatible Django
- **Version** : PostgreSQL 15 Alpine (image légère)

#### Conteneurisation : Docker
- **Justification** : Portabilité, isolation, reproductibilité
- **Orchestration** : Docker Compose pour le développement local

#### Orchestration : Kubernetes
- **Justification** : Standard industriel, scalabilité, haute disponibilité
- **Cluster** : Minikube pour le développement local

#### Automatisation : Ansible
- **Justification** : Agentless, idempotence, configuration déclarative
- **Rôles** : Docker, Kubernetes, Jenkins

#### CI/CD : Jenkins
- **Justification** : Open source, Pipeline as Code, écosystème riche
- **Pipeline** : 5 étapes (Checkout → Lint/Test → Build → Push → Deploy)

### 2.3 Communication entre Services

- **Frontend ↔ Backend** : HTTP/REST avec JSON, CORS configuré
- **Backend ↔ BDD** : PostgreSQL via Django ORM
- **Services Docker** : Réseau bridge, découverte par nom de service
- **Services Kubernetes** : ClusterIP, découverte par DNS interne

*(Pour plus de détails, voir CONCEPTION.md)*

---

## 3. Screenshots et Logs de Déploiement

### 3.1 Déploiement avec Docker Compose

**Commande exécutée** :
```bash
docker compose up -d
```

**Résultat attendu** :
```
[+] Running 4/4
 ✔ Container projet_db       Started
 ✔ Container projet_backend  Started
 ✔ Container projet_frontend Started
```

**Vérification** :
```bash
docker compose ps
```

**Screenshot à ajouter** : Capture d'écran de `docker compose ps` montrant les 3 conteneurs en état "Up"

---

### 3.2 Déploiement sur Kubernetes

**Commandes exécutées** :
```bash
minikube start --driver=docker
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/configmap.yaml
kubectl apply -f k8s/secret.yaml
kubectl apply -f k8s/postgres/
kubectl apply -f k8s/backend/
kubectl apply -f k8s/frontend/
```

**Vérification des pods** :
```bash
kubectl get pods -n projet-devops
```

**Résultat attendu** :
```
NAME                        READY   STATUS    RESTARTS   AGE
backend-7d8f9c4b5-xxxxx      1/1     Running   0          2m
frontend-6b8c7d9e-xxxxx     1/1     Running   0          2m
postgres-5a4b3c2d-xxxxx     1/1     Running   0          3m
```

**Screenshot à ajouter** : Capture d'écran de `kubectl get pods -n projet-devops`

**Vérification des services** :
```bash
kubectl get services -n projet-devops
```

**Résultat attendu** :
```
NAME       TYPE        CLUSTER-IP      EXTERNAL-IP   PORT(S)    AGE
backend    ClusterIP   10.96.123.45    <none>        8000/TCP   2m
frontend   ClusterIP   10.96.234.56    <none>        80/TCP     2m
postgres   ClusterIP   10.96.345.67    <none>        5432/TCP   3m
```

**Screenshot à ajouter** : Capture d'écran de `kubectl get services -n projet-devops`

---

### 3.3 Logs des Services

**Logs Backend** :
```bash
kubectl logs -f deployment/backend -n projet-devops
```

**Logs attendus** :
```
[INFO] Starting gunicorn 21.2.0
[INFO] Listening at: http://0.0.0.0:8000
[INFO] Using worker: sync
[INFO] Booting worker with pid: 8
```

**Screenshot à ajouter** : Capture d'écran des logs du backend

**Logs Frontend** :
```bash
kubectl logs -f deployment/frontend -n projet-devops
```

**Screenshot à ajouter** : Capture d'écran des logs du frontend

---

### 3.4 Test de l'Application

**Accès au Frontend** :
```bash
kubectl port-forward svc/frontend 3000:80 -n projet-devops
```

**URL** : http://localhost:3000

**Screenshot à ajouter** : Capture d'écran de l'application frontend affichant les produits

**Test de l'API** :
```bash
curl http://localhost:8000/api/produits/
```

**Réponse attendue** :
```json
{
  "count": 5,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "nom": "Produit 1",
      "prix": 99.99,
      "stock": 10
    }
  ]
}
```

**Screenshot à ajouter** : Capture d'écran de la réponse de l'API

---

## 4. Pipeline CI/CD

### 4.1 Configuration Jenkins

**Installation** :
- Jenkins installé via Ansible (rôle `jenkins`)
- Accès : http://localhost:8080
- Credentials Docker Hub configurés avec l'ID `docker-hub-credentials`

**Screenshot à ajouter** : Capture d'écran de l'interface Jenkins

---

### 4.2 Pipeline Jenkinsfile

Le pipeline est défini dans `Jenkinsfile` et comprend 5 étapes :

#### Étape 1 : Checkout
```groovy
stage('Checkout') {
    steps {
        echo '📥 Récupération du code source depuis Git...'
    }
}
```

#### Étape 2 : Lint & Test
```groovy
stage('Lint & Test') {
    parallel {
        stage('Test Backend') { ... }
        stage('Lint Frontend') { ... }
    }
}
```

#### Étape 3 : Build Docker Images
```groovy
stage('Build Docker Images') {
    parallel {
        stage('Build Backend') { ... }
        stage('Build Frontend') { ... }
    }
}
```

#### Étape 4 : Push to Docker Hub
```groovy
stage('Push to Docker Hub') {
    steps {
        docker push ${DOCKER_HUB_USER}/projet-devops-backend:${IMAGE_TAG}
        docker push ${DOCKER_HUB_USER}/projet-devops-frontend:${IMAGE_TAG}
    }
}
```

#### Étape 5 : Deploy to Kubernetes
```groovy
stage('Deploy to Kubernetes') {
    steps {
        kubectl apply -f k8s/
        kubectl set image deployment/backend ...
        kubectl set image deployment/frontend ...
    }
}
```

---

### 4.3 Exécution du Pipeline

**Lancement** :
- Cliquer sur "Build Now" dans Jenkins
- Suivre la progression dans "Console Output"

**Screenshot à ajouter** : Capture d'écran du pipeline en cours d'exécution

**Résultat attendu** :
```
Started by user Modou Diagne
[Pipeline] Checkout
[Pipeline] stage (Lint & Test)
[Pipeline] stage (Build Docker Images)
[Pipeline] stage (Push to Docker Hub)
[Pipeline] stage (Deploy to Kubernetes)
Finished: SUCCESS
```

**Screenshot à ajouter** : Capture d'écran du pipeline réussi (vert)

---

### 4.4 Vérification Post-Déploiement

**Images sur Docker Hub** :
- Vérifier que les images sont disponibles sur Docker Hub

**Screenshot à ajouter** : Capture d'écran de Docker Hub montrant les images

**Déploiement Kubernetes** :
```bash
kubectl get pods -n projet-devops
kubectl get services -n projet-devops
```

**Screenshot à ajouter** : Capture d'écran des ressources Kubernetes après déploiement

---

## 5. Conclusion

### 5.1 Résultats Obtenus

Ce projet a permis de mettre en place une infrastructure DevOps complète :

✅ **Application fonctionnelle** : Frontend React + Backend Django + PostgreSQL  
✅ **Conteneurisation** : Dockerfiles optimisés avec multi-stage builds  
✅ **Orchestration** : Déploiement sur Kubernetes avec haute disponibilité  
✅ **Automatisation** : Ansible pour l'installation de l'infrastructure  
✅ **CI/CD** : Pipeline Jenkins complet avec déploiement automatique  

### 5.2 Difficultés Rencontrées

1. **Configuration CORS** : Nécessité de configurer `django-cors-headers` pour permettre les requêtes cross-origin
2. **Images Docker dans Minikube** : Nécessité de construire les images dans le contexte Docker de Minikube
3. **Credentials Jenkins** : Configuration des credentials Docker Hub dans Jenkins
4. **Health checks Kubernetes** : Configuration des probes pour détecter les pods défaillants

### 5.3 Améliorations Futures

- 🔄 **Tests automatisés** : Intégration de tests unitaires et d'intégration dans le pipeline
- 📊 **Monitoring** : Ajout de Prometheus et Grafana pour le monitoring
- 🔒 **Sécurité** : HTTPS, authentification JWT, gestion des secrets avec Vault
- 📈 **Scalabilité** : Auto-scaling horizontal avec HPA (Horizontal Pod Autoscaler)
- 📝 **Documentation API** : Swagger/OpenAPI pour la documentation interactive

### 5.4 Apprentissages

Ce projet a permis de maîtriser :
- Les concepts de microservices et d'architecture distribuée
- La conteneurisation avec Docker
- L'orchestration avec Kubernetes
- L'automatisation avec Ansible
- Les pipelines CI/CD avec Jenkins

---

## Annexes

### A. Commandes Utiles

Voir `GUIDE_UTILISATION.md` pour la liste complète des commandes.

### B. Structure du Projet

Voir `ETAT_PROJET.md` pour la structure complète du projet.

### C. Conception Détaillée

Voir `CONCEPTION.md` pour les détails de l'architecture et des choix techniques.

---

**Fin du Document**

---

## Instructions pour Générer le PDF

1. Installer Pandoc :
```bash
sudo apt install pandoc texlive-latex-base texlive-fonts-recommended
```

2. Générer le PDF :
```bash
pandoc DOCUMENT_SYNTHESE.md -o DOCUMENT_SYNTHESE.pdf --pdf-engine=pdflatex
```

3. Ajouter les screenshots :
   - Ouvrir le PDF avec un éditeur (LibreOffice, Adobe Acrobat)
   - Insérer les captures d'écran aux emplacements indiqués
   - Vérifier que le document fait maximum 10 pages

---

**Document créé le** : Février 2026  
**Version** : 1.0
