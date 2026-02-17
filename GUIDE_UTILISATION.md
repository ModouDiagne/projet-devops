# Guide d'Utilisation - Projet DevOps

Ce guide vous explique comment utiliser chaque composant du projet étape par étape.

---

## 📋 Table des Matières

1. [Prérequis](#prérequis)
2. [Développement Local avec Docker Compose](#développement-local-avec-docker-compose)
3. [Déploiement sur Kubernetes (Minikube)](#déploiement-sur-kubernetes-minikube)
4. [Automatisation avec Ansible](#automatisation-avec-ansible)
5. [Pipeline CI/CD avec Jenkins](#pipeline-cicd-avec-jenkins)

---

## 🔧 Prérequis

### Outils à installer

```bash
# Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
sudo usermod -aG docker $USER

# Minikube
curl -LO https://storage.googleapis.com/minikube/releases/latest/minikube-linux-amd64
sudo install minikube-linux-amd64 /usr/local/bin/minikube

# kubectl
curl -LO "https://dl.k8s.io/release/$(curl -L -s https://dl.k8s.io/release/stable.txt)/bin/linux/amd64/kubectl"
sudo install -o root -g root -m 0755 kubectl /usr/local/bin/kubectl

# Ansible
pip3 install ansible

# Node.js (pour le frontend)
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt-get install -y nodejs

# Python (pour le backend)
sudo apt install python3 python3-pip python3-venv
```

---

## 🐳 Développement Local avec Docker Compose

### Étape 1 : Configuration

```bash
cd projet-devops

# Copier le fichier d'environnement
cp .env.example .env

# Modifier .env selon vos besoins (optionnel)
nano .env
```

### Étape 2 : Démarrer l'application

```bash
# Construire et démarrer tous les services
docker compose up -d

# Voir les logs
docker compose logs -f

# Vérifier que tout fonctionne
docker compose ps
```

### Étape 3 : Accéder à l'application

- **Frontend** : http://localhost:3080
- **Backend API** : http://localhost:8000/api
- **Admin Django** : http://localhost:8000/admin

### Étape 4 : Arrêter l'application

```bash
# Arrêter les services
docker compose down

# Arrêter et supprimer les volumes (⚠️ supprime les données)
docker compose down -v
```

---

## ☸️ Déploiement sur Kubernetes (Minikube)

### Étape 1 : Démarrer Minikube

```bash
# Démarrer Minikube avec Docker comme driver
minikube start --driver=docker

# Vérifier que Minikube fonctionne
minikube status
kubectl get nodes
```

### Étape 2 : Construire les images dans Minikube

**IMPORTANT** : Minikube a son propre contexte Docker. Vous devez construire les images dans ce contexte.

```bash
# Configurer Docker pour utiliser le contexte Minikube
eval $(minikube docker-env)

# Construire les images
cd backend
docker build -t projet-devops-backend:latest .

cd ../frontend
docker build -t projet-devops-frontend:latest .

# Vérifier que les images sont présentes
docker images | grep projet-devops
```

### Étape 3 : Appliquer les manifests Kubernetes

```bash
cd projet-devops

# Appliquer dans l'ordre :
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/configmap.yaml
kubectl apply -f k8s/secret.yaml

# PostgreSQL
kubectl apply -f k8s/postgres/pvc.yaml
kubectl apply -f k8s/postgres/deployment.yaml
kubectl apply -f k8s/postgres/service.yaml

# Attendre que PostgreSQL soit prêt
kubectl wait --for=condition=ready pod -l app=postgres -n projet-devops --timeout=120s

# Backend
kubectl apply -f k8s/backend/deployment.yaml
kubectl apply -f k8s/backend/service.yaml

# Frontend
kubectl apply -f k8s/frontend/deployment.yaml
kubectl apply -f k8s/frontend/service.yaml
```

### Étape 4 : Vérifier le déploiement

```bash
# Voir tous les pods
kubectl get pods -n projet-devops

# Voir les services
kubectl get services -n projet-devops

# Voir les logs d'un pod
kubectl logs -f <nom-du-pod> -n projet-devops
```

### Étape 5 : Accéder à l'application

```bash
# Port-forward pour accéder au frontend
kubectl port-forward svc/frontend 3000:80 -n projet-devops

# Dans un autre terminal, port-forward pour le backend
kubectl port-forward svc/backend 8000:8000 -n projet-devops
```

Accédez ensuite à :
- **Frontend** : http://localhost:3000
- **Backend** : http://localhost:8000/api

### Étape 6 : Nettoyer

```bash
# Supprimer tous les ressources du namespace
kubectl delete namespace projet-devops

# Arrêter Minikube
minikube stop

# Supprimer Minikube (⚠️ supprime tout)
minikube delete
```

---

## 🤖 Automatisation avec Ansible

### Étape 1 : Configuration de l'inventaire

Éditez `ansible/inventory.ini` pour ajouter vos machines :

```ini
[jenkins_server]
localhost ansible_connection=local

[k8s_master]
localhost ansible_connection=local

[dev_servers]
localhost ansible_connection=local
```

### Étape 2 : Exécuter le playbook

```bash
cd ansible

# Mode simulation (dry-run) - recommencé !
ansible-playbook playbook.yml --check

# Exécution réelle
ansible-playbook playbook.yml
```

### Étape 3 : Vérifier l'installation

```bash
# Vérifier Docker
docker --version

# Vérifier kubectl
kubectl version --client

# Vérifier Minikube
minikube version

# Vérifier Jenkins
curl http://localhost:8080
```

---

## 🔄 Pipeline CI/CD avec Jenkins

### Étape 1 : Installer Jenkins

```bash
# Via Ansible (recommandé)
cd ansible
ansible-playbook playbook.yml

# Ou manuellement avec Docker
docker run -d -p 8080:8080 -p 50000:50000 \
  -v jenkins_home:/var/jenkins_home \
  jenkins/jenkins:lts-jdk17
```

### Étape 2 : Configuration initiale de Jenkins

1. **Accéder à Jenkins** : http://localhost:8080

2. **Récupérer le mot de passe initial** :
   ```bash
   docker exec jenkins cat /var/jenkins_home/secrets/initialAdminPassword
   ```

3. **Installer les plugins recommandés** :
   - Git
   - Docker Pipeline
   - Kubernetes CLI

### Étape 3 : Configurer les credentials Docker Hub

1. **Jenkins** → **Manage Jenkins** → **Credentials** → **Add**
2. **Kind** : Username/Password
3. **ID** : `docker-hub-credentials` (⚠️ doit correspondre au Jenkinsfile)
4. **Username** : Votre nom d'utilisateur Docker Hub
5. **Password** : Votre token Docker Hub (ou mot de passe)

### Étape 4 : Créer un pipeline Jenkins

1. **New Item** → **Pipeline**
2. **Nom** : `projet-devops-pipeline`
3. **Pipeline** → **Definition** : `Pipeline script from SCM`
4. **SCM** : `Git`
5. **Repository URL** : URL de votre dépôt Git
6. **Script Path** : `Jenkinsfile`
7. **Save**

### Étape 5 : Modifier le Jenkinsfile

Éditez `Jenkinsfile` ligne 18 :

```groovy
DOCKER_HUB_USER = 'votre_username_dockerhub'  // ← MODIFIEZ ICI
```

### Étape 6 : Lancer le pipeline

1. Cliquez sur **Build Now**
2. Suivez la progression dans **Console Output**

### Étape 7 : Vérifier le déploiement

```bash
# Vérifier que les images sont sur Docker Hub
docker pull votre_username/projet-devops-backend:latest
docker pull votre_username/projet-devops-frontend:latest

# Vérifier les pods Kubernetes
kubectl get pods -n projet-devops
```

---

## 🐛 Résolution de Problèmes

### Docker : Permission denied

```bash
sudo usermod -aG docker $USER
# Puis déconnectez-vous et reconnectez-vous
```

### Minikube : ImagePullBackOff

```bash
# Vérifier que les images sont construites dans Minikube
eval $(minikube docker-env)
docker images | grep projet-devops

# Ou utiliser Docker Hub (modifier imagePullPolicy dans les manifests)
```

### Jenkins : kubectl not found

```bash
# Installer kubectl dans le conteneur Jenkins
docker exec -it jenkins bash
curl -LO "https://dl.k8s.io/release/$(curl -L -s https://dl.k8s.io/release/stable.txt)/bin/linux/amd64/kubectl"
chmod +x kubectl
mv kubectl /usr/local/bin/
```

### Kubernetes : Pods en CrashLoopBackOff

```bash
# Voir les logs du pod
kubectl logs <nom-du-pod> -n projet-devops

# Voir les événements
kubectl describe pod <nom-du-pod> -n projet-devops
```

---

## 📚 Commandes Utiles

### Docker Compose

```bash
docker compose up -d          # Démarrer en arrière-plan
docker compose logs -f        # Voir les logs
docker compose ps             # État des services
docker compose down           # Arrêter
docker compose restart        # Redémarrer
```

### Kubernetes

```bash
kubectl get all -n projet-devops           # Tout voir
kubectl logs -f <pod> -n projet-devops      # Logs en temps réel
kubectl describe pod <pod> -n projet-devops # Détails d'un pod
kubectl exec -it <pod> -n projet-devops -- bash # Shell dans un pod
kubectl port-forward svc/<service> <port-local>:<port-pod> -n projet-devops
```

### Ansible

```bash
ansible-playbook playbook.yml --check      # Simulation
ansible-playbook playbook.yml -v           # Mode verbeux
ansible all -m ping                        # Tester la connexion
```

---

## ✅ Checklist de Validation

- [ ] Docker Compose fonctionne localement
- [ ] Minikube démarre correctement
- [ ] Les images sont construites dans Minikube
- [ ] Les pods Kubernetes sont tous en "Running"
- [ ] L'application est accessible via port-forward
- [ ] Ansible installe tous les outils
- [ ] Jenkins est accessible sur le port 8080
- [ ] Le pipeline Jenkins s'exécute sans erreur
- [ ] Les images sont poussées sur Docker Hub
- [ ] Le déploiement Kubernetes fonctionne via Jenkins

---

**Bon courage avec votre projet !** 🚀
