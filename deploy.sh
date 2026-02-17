#!/bin/bash
# =============================================================================
# deploy.sh - Script de déploiement simplifié
# =============================================================================
#
# Ce script facilite le déploiement de l'application selon l'environnement.
#
# USAGE :
#   ./deploy.sh docker          # Déploie avec Docker Compose
#   ./deploy.sh k8s             # Déploie sur Kubernetes (Minikube)
#   ./deploy.sh k8s-build       # Construit les images et déploie sur K8s
#   ./deploy.sh clean           # Nettoie tout
#
# =============================================================================

set -e  # Arrêter en cas d'erreur

# Couleurs pour les messages
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Fonction pour afficher les messages
info() {
    echo -e "${BLUE}ℹ${NC} $1"
}

success() {
    echo -e "${GREEN}✓${NC} $1"
}

warning() {
    echo -e "${YELLOW}⚠${NC} $1"
}

error() {
    echo -e "${RED}✗${NC} $1"
}

# Fonction d'aide
show_help() {
    echo "Usage: $0 [COMMAND]"
    echo ""
    echo "Commands:"
    echo "  docker          Déploie avec Docker Compose"
    echo "  k8s             Déploie sur Kubernetes (Minikube)"
    echo "  k8s-build       Construit les images et déploie sur K8s"
    echo "  clean           Nettoie tous les déploiements"
    echo "  help            Affiche cette aide"
    echo ""
}

# Fonction : Déploiement Docker Compose
deploy_docker() {
    info "Déploiement avec Docker Compose..."
    
    # Vérifier que Docker Compose est installé
    if ! command -v docker &> /dev/null; then
        error "Docker n'est pas installé !"
        exit 1
    fi
    
    # Vérifier que .env existe
    if [ ! -f .env ]; then
        warning ".env n'existe pas, copie depuis .env.example..."
        cp .env.example .env
    fi
    
    # Démarrer les services
    info "Démarrage des services..."
    docker compose up -d
    
    success "Services démarrés !"
    echo ""
    info "Frontend : http://localhost:3080"
    info "Backend  : http://localhost:8000/api"
    info "Admin    : http://localhost:8000/admin"
    echo ""
    info "Pour voir les logs : docker compose logs -f"
    info "Pour arrêter      : docker compose down"
}

# Fonction : Déploiement Kubernetes
deploy_k8s() {
    info "Déploiement sur Kubernetes (Minikube)..."
    
    # Vérifier que kubectl est installé
    if ! command -v kubectl &> /dev/null; then
        error "kubectl n'est pas installé !"
        exit 1
    fi
    
    # Vérifier que Minikube est démarré
    if ! minikube status &> /dev/null; then
        warning "Minikube n'est pas démarré, démarrage..."
        minikube start --driver=docker
    fi
    
    # Appliquer les manifests dans l'ordre
    info "Application des manifests Kubernetes..."
    
    kubectl apply -f k8s/namespace.yaml
    kubectl apply -f k8s/configmap.yaml
    kubectl apply -f k8s/secret.yaml
    
    kubectl apply -f k8s/postgres/pvc.yaml
    kubectl apply -f k8s/postgres/deployment.yaml
    kubectl apply -f k8s/postgres/service.yaml
    
    info "Attente de PostgreSQL..."
    kubectl wait --for=condition=ready pod -l app=postgres -n projet-devops --timeout=120s || true
    
    kubectl apply -f k8s/backend/deployment.yaml
    kubectl apply -f k8s/backend/service.yaml
    
    kubectl apply -f k8s/frontend/deployment.yaml
    kubectl apply -f k8s/frontend/service.yaml
    
    success "Déploiement Kubernetes terminé !"
    echo ""
    info "Pour voir les pods : kubectl get pods -n projet-devops"
    info "Pour accéder au frontend : kubectl port-forward svc/frontend 3000:80 -n projet-devops"
    info "Pour accéder au backend  : kubectl port-forward svc/backend 8000:8000 -n projet-devops"
}

# Fonction : Construire les images et déployer sur K8s
deploy_k8s_build() {
    info "Construction des images dans Minikube..."
    
    # Configurer Docker pour utiliser Minikube
    eval $(minikube docker-env)
    
    # Construire le backend
    info "Construction de l'image backend..."
    cd backend
    docker build -t projet-devops-backend:latest .
    cd ..
    
    # Construire le frontend
    info "Construction de l'image frontend..."
    cd frontend
    docker build -t projet-devops-frontend:latest .
    cd ..
    
    success "Images construites !"
    
    # Déployer sur Kubernetes
    deploy_k8s
}

# Fonction : Nettoyer
clean() {
    warning "Nettoyage de tous les déploiements..."
    
    # Arrêter Docker Compose
    if [ -f docker-compose.yml ]; then
        info "Arrêt de Docker Compose..."
        docker compose down -v 2>/dev/null || true
    fi
    
    # Supprimer le namespace Kubernetes
    if kubectl get namespace projet-devops &> /dev/null; then
        info "Suppression du namespace Kubernetes..."
        kubectl delete namespace projet-devops
    fi
    
    success "Nettoyage terminé !"
}

# Main : Gestion des arguments
case "${1:-help}" in
    docker)
        deploy_docker
        ;;
    k8s)
        deploy_k8s
        ;;
    k8s-build)
        deploy_k8s_build
        ;;
    clean)
        clean
        ;;
    help|--help|-h)
        show_help
        ;;
    *)
        error "Commande inconnue : $1"
        echo ""
        show_help
        exit 1
        ;;
esac
