# Guide pour Prendre les Screenshots

Ce guide vous explique **exactement** quels screenshots prendre et comment les prendre.

---

## 📸 Liste des Screenshots Nécessaires

### 1. Docker Compose (2 screenshots)

#### Screenshot 1 : Conteneurs en cours d'exécution

**Commande à exécuter** :
```bash
cd projet-devops
docker compose up -d
docker compose ps
```

**Ce que vous devez voir** :
```
NAME                IMAGE                    STATUS
projet_db           postgres:15-alpine       Up X minutes
projet_backend      projet-devops-backend    Up X minutes
projet_frontend     projet-devops-frontend   Up X minutes
```

**Comment prendre le screenshot** :
1. Ouvrez un terminal
2. Exécutez `docker compose ps`
3. Prenez une capture d'écran de tout le terminal
4. Nommez le fichier : `01-docker-compose-ps.png`

---

#### Screenshot 2 : Application Frontend

**Étape 1** : Démarrer l'application
```bash
docker compose up -d
```

**Étape 2** : Ouvrir dans le navigateur
- URL : http://localhost:3080
- Attendez que la page se charge

**Ce que vous devez voir** :
- Page d'accueil avec la liste des produits
- En-tête avec le titre de l'application
- Cartes de produits affichées

**Comment prendre le screenshot** :
1. Ouvrez http://localhost:3080 dans votre navigateur
2. Faites une capture d'écran de la fenêtre du navigateur
3. Nommez le fichier : `02-frontend-application.png`

---

### 2. Kubernetes (4 screenshots)

#### Screenshot 3 : Pods Kubernetes

**Prérequis** : Minikube doit être démarré
```bash
minikube start --driver=docker
```

**Commandes à exécuter** :
```bash
cd projet-devops
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/configmap.yaml
kubectl apply -f k8s/secret.yaml
kubectl apply -f k8s/postgres/
kubectl apply -f k8s/backend/
kubectl apply -f k8s/frontend/

# Attendre quelques secondes
sleep 10

# Voir les pods
kubectl get pods -n projet-devops
```

**Ce que vous devez voir** :
```
NAME                        READY   STATUS    RESTARTS   AGE
backend-xxxxx               1/1     Running   0          Xm
frontend-xxxxx              1/1     Running   0          Xm
postgres-xxxxx              1/1     Running   0          Xm
```

**Comment prendre le screenshot** :
1. Exécutez `kubectl get pods -n projet-devops`
2. Prenez une capture d'écran du terminal
3. Nommez le fichier : `03-k8s-pods.png`

---

#### Screenshot 4 : Services Kubernetes

**Commande à exécuter** :
```bash
kubectl get services -n projet-devops
```

**Ce que vous devez voir** :
```
NAME       TYPE        CLUSTER-IP      EXTERNAL-IP   PORT(S)    AGE
backend    ClusterIP   10.96.xxx.xxx   <none>        8000/TCP   Xm
frontend   ClusterIP   10.96.xxx.xxx   <none>        80/TCP     Xm
postgres   ClusterIP   10.96.xxx.xxx   <none>        5432/TCP   Xm
```

**Comment prendre le screenshot** :
1. Exécutez la commande
2. Capturez l'écran du terminal
3. Nommez le fichier : `04-k8s-services.png`

---

#### Screenshot 5 : Logs d'un Pod

**Commande à exécuter** :
```bash
# Récupérer le nom d'un pod
POD_NAME=$(kubectl get pods -n projet-devops -l app=backend -o jsonpath='{.items[0].metadata.name}')

# Voir les logs
kubectl logs $POD_NAME -n projet-devops --tail=20
```

**Ce que vous devez voir** :
```
[INFO] Starting gunicorn 21.2.0
[INFO] Listening at: http://0.0.0.0:8000
[INFO] Using worker: sync
[INFO] Booting worker with pid: 8
```

**Comment prendre le screenshot** :
1. Exécutez la commande
2. Capturez les logs affichés
3. Nommez le fichier : `05-k8s-logs.png`

---

#### Screenshot 6 : Application via Port-Forward

**Étape 1** : Démarrer le port-forward
```bash
# Dans un terminal
kubectl port-forward svc/frontend 3000:80 -n projet-devops
```

**Étape 2** : Ouvrir dans le navigateur
- URL : http://localhost:3000
- Attendez que la page se charge

**Comment prendre le screenshot** :
1. Ouvrez http://localhost:3000
2. Capturez la fenêtre du navigateur
3. Nommez le fichier : `06-k8s-frontend-portforward.png`

---

### 3. Jenkins (3 screenshots)

#### Screenshot 7 : Interface Jenkins

**Prérequis** : Jenkins doit être démarré
```bash
# Si installé via Ansible
cd ansible
ansible-playbook playbook.yml

# Ou manuellement
docker run -d -p 8080:8080 -v jenkins_home:/var/jenkins_home jenkins/jenkins:lts-jdk17
```

**Étape 1** : Accéder à Jenkins
- URL : http://localhost:8080
- Récupérer le mot de passe initial :
```bash
docker exec jenkins cat /var/jenkins_home/secrets/initialAdminPassword
```

**Étape 2** : Se connecter et créer le pipeline
1. Connectez-vous avec le mot de passe
2. Installez les plugins recommandés
3. Créez un nouveau pipeline (New Item → Pipeline)
4. Configurez-le pour utiliser le Jenkinsfile

**Ce que vous devez voir** :
- Interface Jenkins avec le pipeline créé
- Liste des builds

**Comment prendre le screenshot** :
1. Capturez l'interface Jenkins montrant le pipeline
2. Nommez le fichier : `07-jenkins-interface.png`

---

#### Screenshot 8 : Pipeline en Cours d'Exécution

**Étape 1** : Lancer le pipeline
1. Cliquez sur votre pipeline
2. Cliquez sur "Build Now"

**Étape 2** : Voir la progression
1. Cliquez sur le build en cours
2. Cliquez sur "Console Output"

**Ce que vous devez voir** :
```
Started by user Modou Diagne
[Pipeline] Checkout
[Pipeline] stage (Lint & Test)
[Pipeline] stage (Build Docker Images)
...
```

**Comment prendre le screenshot** :
1. Capturez la console output avec les étapes en cours
2. Nommez le fichier : `08-jenkins-pipeline-running.png`

---

#### Screenshot 9 : Pipeline Réussi

**Attendre** : Que le pipeline se termine avec succès

**Ce que vous devez voir** :
- Indicateur vert (✓) à côté du build
- Message "Finished: SUCCESS"
- Toutes les étapes avec des coches vertes

**Comment prendre le screenshot** :
1. Capturez l'interface montrant le pipeline réussi (vert)
2. Nommez le fichier : `09-jenkins-pipeline-success.png`

---

### 4. API (1 screenshot)

#### Screenshot 10 : Test de l'API

**Option 1 : Avec curl (terminal)**
```bash
# Démarrer l'application
docker compose up -d

# Tester l'API
curl http://localhost:8000/api/produits/ | python3 -m json.tool
```

**Option 2 : Avec le navigateur**
- URL : http://localhost:8000/api/produits/
- Le navigateur affichera le JSON

**Ce que vous devez voir** :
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

**Comment prendre le screenshot** :
1. Capturez la réponse JSON (terminal ou navigateur)
2. Nommez le fichier : `10-api-response.png`

---

## 🛠️ Outils pour Prendre des Screenshots

### Sur Linux

**Méthode 1 : Outil intégré**
- Appuyez sur `PrtSc` (Print Screen) pour capturer tout l'écran
- Ou `Alt + PrtSc` pour capturer la fenêtre active
- L'image sera sauvegardée dans `~/Pictures/`

**Méthode 2 : Outil Flameshot (recommandé)**
```bash
# Installer
sudo apt install flameshot

# Utiliser
flameshot gui
# Sélectionnez la zone à capturer
```

**Méthode 3 : Outil GNOME Screenshot**
```bash
# Installer
sudo apt install gnome-screenshot

# Utiliser
gnome-screenshot -a  # Zone sélectionnée
gnome-screenshot -w  # Fenêtre active
```

### Sur Windows
- `Windows + Shift + S` : Outil de capture intégré
- Ou utilisez l'outil "Capture d'écran"

### Sur macOS
- `Cmd + Shift + 4` : Capture d'une zone
- `Cmd + Shift + 3` : Capture de tout l'écran

---

## 📁 Organisation des Screenshots

Créez un dossier pour organiser vos screenshots :

```bash
mkdir screenshots
```

Placez tous vos screenshots dans ce dossier avec les noms suggérés :
```
screenshots/
├── 01-docker-compose-ps.png
├── 02-frontend-application.png
├── 03-k8s-pods.png
├── 04-k8s-services.png
├── 05-k8s-logs.png
├── 06-k8s-frontend-portforward.png
├── 07-jenkins-interface.png
├── 08-jenkins-pipeline-running.png
├── 09-jenkins-pipeline-success.png
└── 10-api-response.png
```

---

## 📝 Checklist des Screenshots

Avant de générer le PDF, vérifiez que vous avez :

- [ ] Screenshot Docker Compose (conteneurs)
- [ ] Screenshot Frontend (application)
- [ ] Screenshot Kubernetes Pods
- [ ] Screenshot Kubernetes Services
- [ ] Screenshot Kubernetes Logs
- [ ] Screenshot Application via Port-Forward
- [ ] Screenshot Interface Jenkins
- [ ] Screenshot Pipeline en cours
- [ ] Screenshot Pipeline réussi
- [ ] Screenshot Réponse API

---

## 💡 Conseils

1. **Qualité** : Assurez-vous que les screenshots sont lisibles
2. **Taille** : Réduisez la taille si nécessaire (max 1-2 MB par image)
3. **Annotations** : Vous pouvez ajouter des flèches ou du texte pour expliquer
4. **Cohérence** : Utilisez le même style pour tous les screenshots

---

**Bon courage pour les screenshots !** 📸
