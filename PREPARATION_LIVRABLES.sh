#!/bin/bash
# =============================================================================
# PREPARATION_LIVRABLES.sh - Script d'aide pour préparer les livrables
# =============================================================================
#
# Ce script vous guide étape par étape pour :
# 1. Initialiser Git et préparer le dépôt
# 2. Créer l'archive ZIP
# 3. Vérifier que tout est prêt
#
# =============================================================================

set -e

# Couleurs
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
NC='\033[0m'

# Fonctions d'affichage
info() { echo -e "${BLUE}ℹ${NC} $1"; }
success() { echo -e "${GREEN}✓${NC} $1"; }
warning() { echo -e "${YELLOW}⚠${NC} $1"; }
error() { echo -e "${RED}✗${NC} $1"; }
step() { echo -e "\n${CYAN}▶${NC} $1"; }

clear
echo -e "${CYAN}╔════════════════════════════════════════════════════════════╗${NC}"
echo -e "${CYAN}║   PRÉPARATION DES LIVRABLES - PROJET DEVOPS              ║${NC}"
echo -e "${CYAN}╚════════════════════════════════════════════════════════════╝${NC}"
echo ""

# Vérifier qu'on est dans le bon répertoire
if [ ! -f "docker-compose.yml" ] && [ ! -f "Jenkinsfile" ]; then
    error "Ce script doit être exécuté depuis le dossier projet-devops/"
    exit 1
fi

# =============================================================================
# ÉTAPE 1 : Vérification de Git
# =============================================================================
step "ÉTAPE 1 : Vérification de Git"

if git rev-parse --git-dir > /dev/null 2>&1; then
    success "Git est déjà initialisé"
    echo ""
    info "État actuel du dépôt :"
    git status --short | head -10 || echo "Aucun changement"
else
    warning "Git n'est pas encore initialisé"
    echo ""
    read -p "Voulez-vous initialiser Git maintenant ? (o/n) " -n 1 -r
    echo ""
    if [[ $REPLY =~ ^[Oo]$ ]]; then
        info "Initialisation de Git..."
        git init
        success "Git initialisé"
        
        # Vérifier si .gitignore existe
        if [ -f .gitignore ]; then
            success ".gitignore présent"
        else
            warning ".gitignore manquant"
        fi
        
        info "Ajout des fichiers..."
        git add .
        
        info "Premier commit..."
        git commit -m "Initial commit - Projet DevOps complet"
        success "Premier commit créé"
    else
        info "Git ne sera pas initialisé maintenant"
    fi
fi

echo ""
read -p "Appuyez sur Entrée pour continuer..."

# =============================================================================
# ÉTAPE 2 : Création de l'archive ZIP
# =============================================================================
step "ÉTAPE 2 : Création de l'archive ZIP"

if [ -f "create_archive.sh" ]; then
    info "Script create_archive.sh trouvé"
    read -p "Voulez-vous créer l'archive ZIP maintenant ? (o/n) " -n 1 -r
    echo ""
    if [[ $REPLY =~ ^[Oo]$ ]]; then
        ./create_archive.sh
        success "Archive créée !"
    else
        info "Archive non créée maintenant"
    fi
else
    error "Script create_archive.sh non trouvé"
fi

echo ""
read -p "Appuyez sur Entrée pour continuer..."

# =============================================================================
# ÉTAPE 3 : Vérification des fichiers essentiels
# =============================================================================
step "ÉTAPE 3 : Vérification des fichiers essentiels"

FILES_TO_CHECK=(
    "README.md"
    "CONCEPTION.md"
    "DOCUMENT_SYNTHESE.md"
    "GUIDE_LIVRABLES.md"
    "docker-compose.yml"
    "Jenkinsfile"
    "frontend/Dockerfile"
    "backend/Dockerfile"
    "k8s/namespace.yaml"
    "ansible/playbook.yml"
)

MISSING_FILES=()

for file in "${FILES_TO_CHECK[@]}"; do
    if [ -f "$file" ] || [ -d "$file" ]; then
        success "$file ✓"
    else
        error "$file ✗ MANQUANT"
        MISSING_FILES+=("$file")
    fi
done

if [ ${#MISSING_FILES[@]} -eq 0 ]; then
    success "Tous les fichiers essentiels sont présents !"
else
    warning "${#MISSING_FILES[@]} fichier(s) manquant(s)"
fi

echo ""
read -p "Appuyez sur Entrée pour continuer..."

# =============================================================================
# ÉTAPE 4 : Instructions pour GitHub/GitLab
# =============================================================================
step "ÉTAPE 4 : Instructions pour créer le dépôt distant"

echo ""
info "Pour créer le dépôt sur GitHub/GitLab :"
echo ""
echo "1. Allez sur https://github.com (ou https://gitlab.com)"
echo "2. Créez un nouveau dépôt (New Repository)"
echo "3. Nommez-le : projet-devops"
echo "4. Ne cochez PAS 'Initialize with README'"
echo "5. Copiez l'URL du dépôt"
echo ""
echo "Ensuite, exécutez ces commandes :"
echo ""
echo -e "${CYAN}git remote add origin https://github.com/VOTRE_USERNAME/projet-devops.git${NC}"
echo -e "${CYAN}git branch -M main${NC}"
echo -e "${CYAN}git push -u origin main${NC}"
echo ""

read -p "Avez-vous déjà créé le dépôt distant ? (o/n) " -n 1 -r
echo ""
if [[ $REPLY =~ ^[Oo]$ ]]; then
    read -p "Entrez l'URL du dépôt : " REPO_URL
    if [ ! -z "$REPO_URL" ]; then
        git remote add origin "$REPO_URL" 2>/dev/null || git remote set-url origin "$REPO_URL"
        success "Remote ajouté : $REPO_URL"
        
        read -p "Voulez-vous pousser le code maintenant ? (o/n) " -n 1 -r
        echo ""
        if [[ $REPLY =~ ^[Oo]$ ]]; then
            git branch -M main
            git push -u origin main
            success "Code poussé sur le dépôt distant !"
        fi
    fi
fi

# =============================================================================
# ÉTAPE 5 : Résumé
# =============================================================================
step "RÉSUMÉ - Checklist des livrables"

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "📋 LIVRABLES À REMETTRE :"
echo ""
echo "1. ✅ Lien vers le dépôt Git"
if git remote get-url origin > /dev/null 2>&1; then
    success "   Dépôt : $(git remote get-url origin)"
else
    warning "   Dépôt : Non configuré"
fi
echo ""

echo "2. ✅ Archive ZIP"
ARCHIVE=$(ls -1 projet-devops-*.zip 2>/dev/null | head -1)
if [ ! -z "$ARCHIVE" ]; then
    success "   Archive : $ARCHIVE"
    ls -lh "$ARCHIVE" | awk '{print "   Taille : " $5}'
else
    warning "   Archive : Non créée (exécutez ./create_archive.sh)"
fi
echo ""

echo "3. ✅ Document PDF de synthèse"
if [ -f "DOCUMENT_SYNTHESE.pdf" ]; then
    success "   PDF : DOCUMENT_SYNTHESE.pdf"
else
    warning "   PDF : Non généré"
    info "   Pour générer : pandoc DOCUMENT_SYNTHESE.md -o DOCUMENT_SYNTHESE.pdf"
fi
echo ""

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
info "📝 PROCHAINES ÉTAPES :"
echo ""
echo "1. Prendre les screenshots (voir GUIDE_SCREENSHOTS.md)"
echo "2. Ajouter les screenshots au PDF"
echo "3. Vérifier que le PDF fait maximum 10 pages"
echo "4. Créer l'archive ZIP si pas encore fait"
echo "5. Pousser le code sur Git si pas encore fait"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

success "Script terminé ! Consultez GUIDE_LIVRABLES.md pour plus de détails."
