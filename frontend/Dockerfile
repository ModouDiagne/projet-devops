# =============================================================================
# Dockerfile - frontend/Dockerfile
# =============================================================================
#
# Ce Dockerfile utilise un "Multi-Stage Build" (construction en 2 étapes)
# 
# POURQUOI ?
# - React doit être "compilé" (build) pour produire des fichiers statiques
# - On a besoin de Node.js pour compiler, mais PAS pour servir le site
# - On utilise Nginx pour servir les fichiers statiques (rapide et léger)
#
# RÉSULTAT :
# - Étape 1 : Node.js compile le code React → dossier dist/
# - Étape 2 : Nginx sert les fichiers de dist/
# - Taille finale : ~25MB au lieu de ~1GB !
#
# =============================================================================


# =============================================================================
# ÉTAPE 1 : Build (Construction)
# =============================================================================
# "AS build" donne un nom à cette étape pour pouvoir y faire référence plus tard
# -----------------------------------------------------------------------------
FROM node:18-alpine AS build

# Définir le dossier de travail
WORKDIR /app

# -----------------------------------------------------------------------------
# ASTUCE D'OPTIMISATION : Copier package.json EN PREMIER
# -----------------------------------------------------------------------------
# Docker met en cache chaque étape (layer caching)
# Si on copie package.json d'abord et qu'il ne change pas,
# Docker réutilise le cache pour npm install (très lent)
# 
# ORDRE OPTIMAL :
# 1. package.json → npm install → MIS EN CACHE
# 2. Code source → npm run build → Exécuté à chaque changement
# -----------------------------------------------------------------------------
COPY package*.json ./

# Installer les dépendances de développement
# (nécessaires pour le build : vite, react-scripts, etc.)
RUN npm install

# Copier le reste du code source
COPY . .

# -----------------------------------------------------------------------------
# VARIABLE D'ENVIRONNEMENT POUR L'API
# -----------------------------------------------------------------------------
# Pendant le build, Vite remplace import.meta.env.VITE_API_URL par cette valeur
# On utilise /api car Nginx va faire le proxy vers le backend
# -----------------------------------------------------------------------------
ARG VITE_API_URL=/api
ENV VITE_API_URL=$VITE_API_URL

# Construire l'application pour la production
# Crée le dossier dist/ avec les fichiers HTML/CSS/JS optimisés
RUN npm run build


# =============================================================================
# ÉTAPE 2 : Production (Serveur Nginx)
# =============================================================================
# On part d'une image Nginx légère (Alpine Linux)
# Cette étape NE CONTIENT PAS Node.js, seulement Nginx + nos fichiers
# -----------------------------------------------------------------------------
FROM nginx:alpine

# -----------------------------------------------------------------------------
# POURQUOI NGINX ?
# -----------------------------------------------------------------------------
# Nginx est un serveur web ultra-rapide et léger, idéal pour :
# - Servir des fichiers statiques (HTML, CSS, JS, images)
# - Gérer des milliers de connexions simultanées
# - Faire du reverse proxy (rediriger /api vers Django)
# - Faire du load balancing
#
# Nginx est utilisé par ~30% des sites web dans le monde !
# -----------------------------------------------------------------------------

# Copier les fichiers construits depuis l'étape "build"
# --from=build signifie "depuis l'étape nommée build"
COPY --from=build /app/dist /usr/share/nginx/html

# Copier notre configuration Nginx personnalisée
# (on va créer ce fichier après)
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Exposer le port 80 (HTTP standard)
EXPOSE 80

# Nginx démarre automatiquement, pas besoin de CMD personnalisé
# "daemon off" garde Nginx au premier plan (nécessaire pour Docker)
CMD ["nginx", "-g", "daemon off;"]
