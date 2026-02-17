"""
Django settings for config project.

CONFIGURATION DU PROJET E-COMMERCE DEVOPS
=========================================

Ce fichier contrôle TOUT le comportement de Django :
- Quelles applications sont installées
- Comment se connecter à la base de données
- Les paramètres de sécurité
- La langue et le fuseau horaire

Pour comprendre chaque paramètre, lisez les commentaires ci-dessous.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Charger les variables d'environnement depuis un fichier .env (s'il existe)
# Utile pour ne pas mettre les mots de passe dans le code
load_dotenv()

# =============================================================================
# CHEMINS DE BASE
# =============================================================================

# BASE_DIR = dossier "backend/" (parent du dossier "config/")
BASE_DIR = Path(__file__).resolve().parent.parent


# =============================================================================
# SÉCURITÉ
# =============================================================================

# SECRET_KEY : Clé secrète utilisée pour le chiffrement (sessions, tokens, etc.)
# En production, cette clé doit être unique et secrète !
# os.getenv() essaie d'abord de lire depuis l'environnement, sinon utilise la valeur par défaut
SECRET_KEY = os.getenv('SECRET_KEY', 'django-insecure-dev-key-change-in-production')

# DEBUG = True : Affiche les erreurs détaillées (utile en développement)
# DEBUG = False : Cache les erreurs (obligatoire en production pour la sécurité)
DEBUG = os.getenv('DEBUG', 'True').lower() == 'true'

# ALLOWED_HOSTS : Liste des domaines autorisés à accéder à l'application
# En développement : localhost et 127.0.0.1
# En production : votre nom de domaine (ex: monsite.com)
ALLOWED_HOSTS = os.getenv('ALLOWED_HOSTS', 'localhost,127.0.0.1').split(',')


# =============================================================================
# APPLICATIONS INSTALLÉES
# =============================================================================

# Chaque "app" est un module qui ajoute des fonctionnalités
INSTALLED_APPS = [
    # --- Applications Django par défaut ---
    "django.contrib.admin",          # Interface d'administration (/admin/)
    "django.contrib.auth",           # Système d'authentification (login, users)
    "django.contrib.contenttypes",   # Gestion des types de contenu
    "django.contrib.sessions",       # Sessions utilisateur
    "django.contrib.messages",       # Messages flash (notifications)
    "django.contrib.staticfiles",    # Fichiers statiques (CSS, JS, images)
    
    # --- Applications tierces (installées via pip) ---
    "rest_framework",                # Django REST Framework - pour créer des APIs
    "corsheaders",                   # Gestion CORS - permet à React d'appeler Django
    
    # --- Notre application ---
    "api",                           # Notre app avec les modèles Utilisateur et Produit
]

# =============================================================================
# MIDDLEWARE
# =============================================================================

# Les middlewares traitent chaque requête/réponse dans l'ordre
# C'est comme une chaîne de filtres
MIDDLEWARE = [
    # IMPORTANT: corsheaders DOIT être en premier !
    "corsheaders.middleware.CorsMiddleware",
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

# =============================================================================
# CONFIGURATION DES URLS ET TEMPLATES
# =============================================================================

# Fichier principal qui définit toutes les URLs du projet
ROOT_URLCONF = "config.urls"

# Configuration des templates HTML (utilisé par l'interface admin)
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

# Point d'entrée WSGI (pour le serveur web)
WSGI_APPLICATION = "config.wsgi.application"


# =============================================================================
# BASE DE DONNÉES
# =============================================================================

# En DÉVELOPPEMENT : On utilise SQLite (simple fichier, pas d'installation)
# En PRODUCTION (Docker) : On utilise PostgreSQL

# Fonction pour parser DATABASE_URL (format: postgres://user:password@host:port/dbname)
def parse_database_url(url):
    """
    Parse une URL de base de données PostgreSQL.
    Format: postgres://utilisateur:motdepasse@hôte:port/nom_base
    """
    import re
    # Expression régulière pour extraire les composants
    pattern = r'postgres://([^:]+):([^@]+)@([^:]+):(\d+)/(.+)'
    match = re.match(pattern, url)
    if match:
        return {
            'user': match.group(1),
            'password': match.group(2),
            'host': match.group(3),
            'port': match.group(4),
            'name': match.group(5),
        }
    return None

# Si DATABASE_URL est défini (en production/Docker), utiliser PostgreSQL
DATABASE_URL = os.getenv('DATABASE_URL')
if DATABASE_URL:
    db_config = parse_database_url(DATABASE_URL)
    if db_config:
        DATABASES = {
            "default": {
                "ENGINE": "django.db.backends.postgresql",
                "NAME": db_config['name'],
                "USER": db_config['user'],
                "PASSWORD": db_config['password'],
                "HOST": db_config['host'],
                "PORT": db_config['port'],
            }
        }
    else:
        # Fallback si le parsing échoue
        DATABASES = {
            "default": {
                "ENGINE": "django.db.backends.postgresql",
                "NAME": os.getenv('POSTGRES_DB', 'projet_db'),
                "USER": os.getenv('POSTGRES_USER', 'projet_user'),
                "PASSWORD": os.getenv('POSTGRES_PASSWORD', 'projet_password'),
                "HOST": os.getenv('DB_HOST', 'db'),
                "PORT": os.getenv('DB_PORT', '5432'),
            }
        }
else:
    # Sinon, utiliser SQLite (développement local sans Docker)
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": BASE_DIR / "db.sqlite3",
        }
    }


# =============================================================================
# VALIDATION DES MOTS DE PASSE
# =============================================================================

# Règles de validation pour les mots de passe des utilisateurs
AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]


# =============================================================================
# INTERNATIONALISATION (Langue et Fuseau Horaire)
# =============================================================================

# Langue de l'interface (français)
LANGUAGE_CODE = "fr-fr"

# Fuseau horaire (Sénégal)
TIME_ZONE = "Africa/Dakar"

# Activer les traductions
USE_I18N = True

# Utiliser les fuseaux horaires
USE_TZ = True


# =============================================================================
# FICHIERS STATIQUES (CSS, JavaScript, Images)
# =============================================================================

STATIC_URL = "static/"
STATIC_ROOT = BASE_DIR / "staticfiles"


# =============================================================================
# CONFIGURATION PAR DÉFAUT
# =============================================================================

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"


# =============================================================================
# DJANGO REST FRAMEWORK
# =============================================================================

# Configuration de l'API REST
REST_FRAMEWORK = {
    # Permissions : qui peut accéder à l'API ?
    # AllowAny = tout le monde (pour le développement)
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.AllowAny',
    ],
    # Pagination : combien d'éléments par page ?
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 10,
}


# =============================================================================
# CORS (Cross-Origin Resource Sharing)
# =============================================================================

# CORS permet au frontend React de communiquer avec Django
# Sans CORS, le navigateur bloquerait les requêtes !

CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",      # React en développement (create-react-app)
    "http://127.0.0.1:3000",
    "http://localhost:5173",      # React en développement (Vite)
    "http://127.0.0.1:5173",
    "http://localhost",           # Frontend en production (Docker/Nginx)
    "http://127.0.0.1",
    "http://localhost:80",
    "http://127.0.0.1:80",
]

# En mode DEBUG, on autorise toutes les origines (pratique pour tester)
CORS_ALLOW_ALL_ORIGINS = DEBUG


# =============================================================================
# MODÈLE UTILISATEUR PERSONNALISÉ
# =============================================================================

# On utilise notre propre modèle Utilisateur (défini dans api/models.py)
# au lieu du modèle par défaut de Django
AUTH_USER_MODEL = 'api.Utilisateur'
