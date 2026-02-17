"""
URLS PRINCIPALES - config/urls.py
=================================

C'est le fichier "racine" des URLs.
Toutes les requêtes passent d'abord par ici.

STRUCTURE:
----------
http://localhost:8000/admin/  → Interface d'administration Django
http://localhost:8000/api/    → Notre API REST (redirigé vers api/urls.py)
"""

from django.contrib import admin
from django.urls import path, include


urlpatterns = [
    # -------------------------------------------------------------------------
    # ADMINISTRATION DJANGO
    # -------------------------------------------------------------------------
    # Interface graphique pour gérer les données (utilisateurs, produits, etc.)
    # Accessible à : http://localhost:8000/admin/
    path("admin/", admin.site.urls),
    
    # -------------------------------------------------------------------------
    # API REST
    # -------------------------------------------------------------------------
    # Toutes les URLs commençant par "api/" sont gérées par api/urls.py
    # include('api.urls') = "Va chercher les URLs dans le fichier api/urls.py"
    #
    # Exemples:
    # - http://localhost:8000/api/            → Page d'accueil de l'API
    # - http://localhost:8000/api/produits/   → Liste des produits
    # - http://localhost:8000/api/health/     → Vérification de santé
    path("api/", include('api.urls')),
]
