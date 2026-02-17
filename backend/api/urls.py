"""
URLS DE L'API - api/urls.py
===========================

Ce fichier définit les ROUTES (URLs) de notre API.

ROUTER:
-------
Un Router génère AUTOMATIQUEMENT les URLs pour un ViewSet.
Pour chaque ViewSet enregistré, il crée :
- /prefix/          → list, create
- /prefix/{id}/     → retrieve, update, destroy
- /prefix/action/   → actions personnalisées

EXEMPLE:
--------
router.register('produits', ProduitViewSet)

Génère automatiquement:
- GET    /produits/          → ProduitViewSet.list()
- POST   /produits/          → ProduitViewSet.create()
- GET    /produits/1/        → ProduitViewSet.retrieve()
- PUT    /produits/1/        → ProduitViewSet.update()
- DELETE /produits/1/        → ProduitViewSet.destroy()
- GET    /produits/stats/    → ProduitViewSet.stats()      (notre @action)
- GET    /produits/en_stock/ → ProduitViewSet.en_stock()   (notre @action)
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter

# Importer nos ViewSets
from .views import (
    UtilisateurViewSet,
    CategorieViewSet,
    ProduitViewSet,
    HealthCheckViewSet
)


# =============================================================================
# CRÉATION DU ROUTER
# =============================================================================

# DefaultRouter génère les URLs automatiquement ET crée une page d'accueil
# qui liste tous les endpoints disponibles (pratique pour explorer l'API !)
router = DefaultRouter()


# =============================================================================
# ENREGISTREMENT DES VIEWSETS
# =============================================================================

# Syntaxe: router.register('prefix-url', ViewSetClass, basename='nom')
#
# - 'prefix-url' : Le début de l'URL (ex: 'produits' → /api/produits/)
# - ViewSetClass : La classe ViewSet à utiliser
# - basename     : Nom utilisé pour les noms d'URL (optionnel si queryset défini)

router.register(
    r'utilisateurs',        # URL: /api/utilisateurs/
    UtilisateurViewSet,     # ViewSet à utiliser
    basename='utilisateur'  # Nom pour les URLs (utilisateur-list, utilisateur-detail, etc.)
)

router.register(
    r'categories',          # URL: /api/categories/
    CategorieViewSet,
    basename='categorie'
)

router.register(
    r'produits',            # URL: /api/produits/
    ProduitViewSet,
    basename='produit'
)

router.register(
    r'health',              # URL: /api/health/
    HealthCheckViewSet,
    basename='health'
)


# =============================================================================
# URLS GÉNÉRÉES
# =============================================================================

# Le router a maintenant généré les URLs suivantes :
#
# UTILISATEURS:
# - GET    /api/utilisateurs/          → Liste des utilisateurs
# - POST   /api/utilisateurs/          → Créer un utilisateur
# - GET    /api/utilisateurs/{id}/     → Détail d'un utilisateur
# - PUT    /api/utilisateurs/{id}/     → Modifier un utilisateur
# - DELETE /api/utilisateurs/{id}/     → Supprimer un utilisateur
# - GET    /api/utilisateurs/stats/    → Statistiques
#
# CATÉGORIES:
# - GET    /api/categories/            → Liste des catégories
# - POST   /api/categories/            → Créer une catégorie
# - GET    /api/categories/{id}/       → Détail d'une catégorie
# - PUT    /api/categories/{id}/       → Modifier une catégorie
# - DELETE /api/categories/{id}/       → Supprimer une catégorie
# - GET    /api/categories/{id}/produits/ → Produits de la catégorie
#
# PRODUITS:
# - GET    /api/produits/              → Liste des produits
# - POST   /api/produits/              → Créer un produit
# - GET    /api/produits/{id}/         → Détail d'un produit
# - PUT    /api/produits/{id}/         → Modifier un produit
# - DELETE /api/produits/{id}/         → Supprimer un produit
# - GET    /api/produits/stats/        → Statistiques
# - GET    /api/produits/en_stock/     → Produits en stock
#
# HEALTH:
# - GET    /api/health/                → Vérification de santé


# =============================================================================
# EXPORT DES URLS
# =============================================================================

# urlpatterns est la liste des URLs que Django va utiliser
# include(router.urls) ajoute toutes les URLs générées par le router

urlpatterns = [
    path('', include(router.urls)),
]
