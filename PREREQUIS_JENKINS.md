# Prérequis Jenkins pour le pipeline projet-devops

Ce pipeline a besoin que **Docker** (et éventuellement **kubectl**) soit disponible sur la machine qui exécute les jobs Jenkins.

## Erreur « docker: not found »

Si vous voyez dans la console Jenkins :

- `docker: not found` à l’étape **Build Docker Images**

c’est que la commande `docker` n’est pas installée (ou pas dans le `PATH`) sur l’**agent** qui exécute le pipeline (souvent la même machine que le serveur Jenkins).

## Solutions

### 1. Jenkins sur une machine Linux (VM ou serveur)

Installez Docker sur cette machine, puis assurez-vous que l’utilisateur qui lance les jobs peut l’utiliser :

```bash
# Exemple Ubuntu/Debian
sudo apt-get update
sudo apt-get install -y docker.io
sudo usermod -aG docker jenkins   # ou le user qui exécute Jenkins
# Redémarrer Jenkins après
```

### 2. Jenkins dans un conteneur Docker

Pour que le conteneur Jenkins puisse lancer `docker build`, il faut lui donner accès au démon Docker de l’hôte. Au lancement du conteneur :

- Montez le socket Docker : `-v /var/run/docker.sock:/var/run/docker.sock`
- Installez le client Docker **à l’intérieur** du conteneur Jenkins (l’image officielle `jenkins/jenkins` ne l’inclut pas par défaut)

Exemple avec une image Jenkins qui inclut Docker (Docker-in-Docker ou image personnalisée) :

```bash
docker run -d \
  -v /var/run/docker.sock:/var/run/docker.sock \
  -v jenkins_home:/var/jenkins_home \
  -p 8080:8080 \
  jenkins/jenkins:lts
```

Puis dans le conteneur, installez le client Docker (via un Dockerfile dérivé ou en entrant dans le conteneur) :

```bash
# Dans le conteneur (en root ou avec les droits nécessaires)
apt-get update && apt-get install -y docker.io
```

Ou utilisez une image comme `jenkins/jenkins:lts` et ajoutez Docker via un Dockerfile personnalisé.

### 3. Agent Jenkins dédié (nœud)

Configurez un **agent** (nœud) Jenkins sur une machine où Docker est déjà installé, et dans le job utilisez ce nœud (par exemple en remplaçant `agent any` par `agent { label 'docker' }` après avoir étiqueté le nœud).

## Autres prérequis

- **Docker Hub** : dans le Jenkinsfile, remplacez `votre_username_dockerhub` par votre identifiant Docker Hub, et créez des identifiants Jenkins (Manage Jenkins → Credentials) avec l’ID `docker-hub-credentials` (utilisateur + mot de passe ou token).
- **Kubernetes** : l’étape « Deploy to Kubernetes » nécessite `kubectl` configuré (fichier kubeconfig ou contexte) sur l’agent qui exécute le pipeline.

## Vérification rapide

Après configuration, un job qui exécute sur la même machine que Jenkins peut vérifier Docker avec :

```bash
docker --version
```

Si cette commande fonctionne dans le même environnement que les jobs (même utilisateur, même `PATH`), le pipeline pourra passer l’étape « Build Docker Images ».
