#!/bin/bash
# =============================================================================
# create_archive.sh - Script pour créer l'archive ZIP du projet
# =============================================================================
#
# Ce script crée une archive ZIP complète du projet, en excluant :
# - node_modules/
# - __pycache__/
# - .env (fichiers sensibles)
# - Fichiers temporaires
#
# USAGE :
#   ./create_archive.sh
#
# =============================================================================

set -e

# Couleurs
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m'

# Nom de l'archive
ARCHIVE_NAME="projet-devops-modou-diagne-$(date +%Y%m%d).zip"
PROJECT_DIR="projet-devops"

echo -e "${BLUE}📦 Création de l'archive du projet...${NC}"

# Vérifier qu'on est dans le bon répertoire
if [ ! -f "docker-compose.yml" ] && [ ! -f "Jenkinsfile" ]; then
    echo "❌ Erreur : Ce script doit être exécuté depuis le dossier projet-devops/"
    exit 1
fi

# Créer un répertoire temporaire pour l'archive
TEMP_DIR=$(mktemp -d)
ARCHIVE_DIR="$TEMP_DIR/$PROJECT_DIR"

echo -e "${BLUE}📁 Copie des fichiers...${NC}"

# Copier tous les fichiers en excluant les dossiers/fichiers à ignorer
rsync -av \
    --exclude='node_modules' \
    --exclude='__pycache__' \
    --exclude='*.pyc' \
    --exclude='.env' \
    --exclude='*.log' \
    --exclude='.git' \
    --exclude='.gitignore' \
    --exclude='dist' \
    --exclude='build' \
    --exclude='.venv' \
    --exclude='venv' \
    --exclude='env' \
    --exclude='*.swp' \
    --exclude='*.swo' \
    --exclude='.DS_Store' \
    --exclude='Thumbs.db' \
    --exclude='.vscode' \
    --exclude='.cursor' \
    --exclude='*.tmp' \
    --exclude='*.temp' \
    ./ "$ARCHIVE_DIR/"

# Créer un fichier README dans l'archive
cat > "$ARCHIVE_DIR/README_ARCHIVE.txt" << EOF
Archive du Projet DevOps - Modou Diagne
========================================

Date de création : $(date)
Version : 1.0

CONTENU DE L'ARCHIVE
--------------------
Cette archive contient tous les fichiers nécessaires au projet :
- Frontend React
- Backend Django
- Configuration Docker
- Manifests Kubernetes
- Playbooks Ansible
- Pipeline Jenkins
- Documentation complète

INSTALLATION
------------
1. Extraire l'archive
2. Suivre les instructions dans GUIDE_UTILISATION.md

STRUCTURE
---------
projet-devops/
├── frontend/          Application React
├── backend/           API Django
├── k8s/               Manifests Kubernetes
├── ansible/           Playbooks Ansible
├── docker-compose.yml Configuration Docker Compose
├── Jenkinsfile        Pipeline CI/CD
└── Documentation/     Guides et documentation

Pour plus d'informations, consultez :
- README.md : Documentation principale
- GUIDE_UTILISATION.md : Guide étape par étape
- CONCEPTION.md : Architecture et choix techniques
- DOCUMENT_SYNTHESE.md : Document de synthèse

Auteur : Modou Diagne
Formation : Master Systèmes d'Information
EOF

# Créer l'archive ZIP
echo -e "${BLUE}🗜️  Compression de l'archive...${NC}"
cd "$TEMP_DIR"
zip -r "$ARCHIVE_NAME" "$PROJECT_DIR" -q

# Déplacer l'archive dans le répertoire courant
mv "$ARCHIVE_NAME" "$OLDPWD/"

# Nettoyer
cd "$OLDPWD"
rm -rf "$TEMP_DIR"

echo -e "${GREEN}✅ Archive créée : $ARCHIVE_NAME${NC}"
echo ""
echo "📋 Taille de l'archive :"
ls -lh "$ARCHIVE_NAME" | awk '{print $5}'
echo ""
echo "📝 Pour vérifier le contenu :"
echo "   unzip -l $ARCHIVE_NAME"
