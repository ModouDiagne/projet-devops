# =============================================================================
# DOCKERFILE BACKEND - backend/Dockerfile
# =============================================================================
#
# Ce fichier contient les instructions pour construire l'IMAGE Docker du backend.
# Une image est comme une "photo" de l'application avec tout ce qu'il faut pour
# la faire fonctionner.
#
# COMMANDE POUR CONSTRUIRE:
#   docker build -t ecommerce-backend .
#
# COMMANDE POUR LANCER:
#   docker run -p 8000:8000 ecommerce-backend
#
# =============================================================================

# -----------------------------------------------------------------------------
# ÉTAPE 1: Image de base
# -----------------------------------------------------------------------------
# FROM = Point de départ. On ne part pas de zéro, on utilise une image existante.
#
# python:3.9-slim signifie:
# - python:3.9 = Python version 3.9 préinstallé
# - slim = Version légère (moins de packages inutiles = image plus petite)
#
# Autres options possibles:
# - python:3.9         → Image complète (~900MB)
# - python:3.9-slim    → Image légère (~150MB) ← Notre choix
# - python:3.9-alpine  → Image ultra-légère (~50MB) mais peut poser des problèmes
# -----------------------------------------------------------------------------
FROM python:3.9-slim

# -----------------------------------------------------------------------------
# ÉTAPE 2: Métadonnées (optionnel mais recommandé)
# -----------------------------------------------------------------------------
# LABEL ajoute des informations sur l'image (auteur, version, description)
# Ces infos sont visibles avec: docker inspect <image>
# -----------------------------------------------------------------------------
LABEL maintainer="modou@gmail.com"
LABEL description="API Backend Django pour l'application E-Commerce"
LABEL version="1.0"

# -----------------------------------------------------------------------------
# ÉTAPE 3: Variables d'environnement
# -----------------------------------------------------------------------------
# ENV définit des variables d'environnement disponibles dans le conteneur.
#
# PYTHONDONTWRITEBYTECODE=1
#   → Python ne crée pas de fichiers .pyc (bytecode compilé)
#   → Économise de l'espace et évite des problèmes de cache
#
# PYTHONUNBUFFERED=1
#   → La sortie Python n'est pas mise en tampon
#   → Les logs s'affichent immédiatement (important pour Docker)
# -----------------------------------------------------------------------------
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# -----------------------------------------------------------------------------
# ÉTAPE 4: Répertoire de travail
# -----------------------------------------------------------------------------
# WORKDIR crée le dossier s'il n'existe pas ET s'y déplace.
# Toutes les commandes suivantes seront exécutées depuis ce dossier.
#
# C'est comme faire: mkdir -p /app && cd /app
# -----------------------------------------------------------------------------
WORKDIR /app

# -----------------------------------------------------------------------------
# ÉTAPE 5: Installer les dépendances système
# -----------------------------------------------------------------------------
# RUN exécute une commande pendant la CONSTRUCTION de l'image.
#
# apt-get update        → Met à jour la liste des packages disponibles
# apt-get install -y    → Installe des packages (-y = répondre oui automatiquement)
#   - gcc               → Compilateur C (nécessaire pour certains packages Python)
#   - libpq-dev         → Bibliothèque PostgreSQL (pour psycopg2)
#   - curl              → Pour faire des requêtes HTTP (utile pour health checks)
# 
# rm -rf /var/lib/apt/lists/*  → Nettoie le cache apt pour réduire la taille de l'image
#
# ASTUCE: On combine les commandes avec && pour créer UNE SEULE couche
#         (moins de couches = image plus petite et plus rapide)
# -----------------------------------------------------------------------------
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    libpq-dev \
    curl \
    && rm -rf /var/lib/apt/lists/*

# -----------------------------------------------------------------------------
# ÉTAPE 6: Copier et installer les dépendances Python
# -----------------------------------------------------------------------------
# On copie SEULEMENT requirements.txt d'abord (pas tout le code).
#
# POURQUOI ?
# Docker utilise un CACHE pour les couches. Si requirements.txt n'a pas changé,
# Docker réutilise la couche en cache au lieu de réinstaller tout.
#
# Si on copiait tout le code d'abord, un simple changement dans views.py
# forcerait à réinstaller toutes les dépendances = perte de temps !
#
# COPY source destination
# - source: chemin sur votre machine (relatif au Dockerfile)
# - destination: chemin dans le conteneur
# -----------------------------------------------------------------------------
COPY requirements.txt .

# Installer les dépendances Python
# --no-cache-dir = ne pas garder le cache pip (réduit la taille de l'image)
RUN pip install --no-cache-dir -r requirements.txt

# -----------------------------------------------------------------------------
# ÉTAPE 7: Copier le reste du code de l'application
# -----------------------------------------------------------------------------
# Maintenant on copie TOUT le reste du code.
# Le "." signifie "tout le dossier courant" → vers /app dans le conteneur
# -----------------------------------------------------------------------------
COPY . .

# -----------------------------------------------------------------------------
# ÉTAPE 8: Collecter les fichiers statiques
# -----------------------------------------------------------------------------
# Django a besoin de rassembler tous les fichiers statiques (CSS, JS, images)
# dans un seul dossier pour la production.
#
# Cette commande:
# 1. Cherche tous les fichiers statiques dans les apps Django
# 2. Les copie dans le dossier STATIC_ROOT (défini dans settings.py)
#
# --noinput = pas de confirmation interactive
# -----------------------------------------------------------------------------
RUN python manage.py collectstatic --noinput

# -----------------------------------------------------------------------------
# ÉTAPE 9: Déclarer le port exposé
# -----------------------------------------------------------------------------
# EXPOSE ne publie PAS réellement le port, c'est juste de la DOCUMENTATION.
# Ça indique aux autres développeurs quel port l'application utilise.
#
# Pour vraiment exposer le port, on utilise -p lors du docker run:
# docker run -p 8000:8000 mon-image
# -----------------------------------------------------------------------------
EXPOSE 8000

# -----------------------------------------------------------------------------
# ÉTAPE 10: Commande de démarrage
# -----------------------------------------------------------------------------
# CMD définit la commande exécutée quand le conteneur DÉMARRE.
#
# On utilise Gunicorn au lieu de "python manage.py runserver" car:
# - runserver = serveur de DÉVELOPPEMENT (pas sécurisé, pas performant)
# - gunicorn = serveur de PRODUCTION (sécurisé, performant, multi-workers)
#
# Paramètres:
# - --bind 0.0.0.0:8000 = Écouter sur toutes les interfaces, port 8000
# - --workers 3          = 3 processus pour gérer les requêtes en parallèle
# - config.wsgi:application = Point d'entrée de l'application Django
#
# FORMAT:
# CMD peut être écrit de deux façons:
# - CMD ["gunicorn", "config.wsgi"] → Forme "exec" (recommandée)
# - CMD gunicorn config.wsgi       → Forme "shell"
#
# La forme exec est préférée car:
# - Le processus reçoit directement les signaux (SIGTERM, etc.)
# - Pas de shell intermédiaire = plus efficace
# -----------------------------------------------------------------------------
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "3", "config.wsgi:application"]
