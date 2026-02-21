#!/bin/bash
# =============================================================================
# PUSH_TO_GITHUB.sh - Script pour pousser le code sur GitHub
# =============================================================================

set -e

GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m'

echo -e "${BLUE}🚀 Poussage du code sur GitHub...${NC}"
echo ""

# Vérifier que le remote est configuré
if ! git remote get-url origin > /dev/null 2>&1; then
    echo -e "${YELLOW}⚠ Remote 'origin' non configuré${NC}"
    echo "Configuration du remote..."
    git remote add origin https://github.com/ModouDiagne/projet-devops.git
fi

# Vérifier qu'on est sur la branche main
git branch -M main

# Pousser le code
echo -e "${BLUE}📤 Poussage vers GitHub...${NC}"
git push -u origin main

echo ""
echo -e "${GREEN}✅ Code poussé avec succès !${NC}"
echo ""
echo "🔗 Lien du dépôt : https://github.com/ModouDiagne/projet-devops"
