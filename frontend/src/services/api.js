/**
 * SERVICE API - src/services/api.js
 * ==================================
 * 
 * Ce fichier centralise TOUS les appels à l'API Django.
 * 
 * POURQUOI UN FICHIER SÉPARÉ ?
 * ----------------------------
 * 1. Si l'URL de l'API change, on modifie UN SEUL endroit
 * 2. Réutilisable dans tous les composants
 * 3. Plus facile à tester et maintenir
 * 
 * AXIOS vs FETCH:
 * ---------------
 * - fetch() : Natif JavaScript, plus verbeux
 * - axios   : Bibliothèque plus simple, gère automatiquement JSON
 */

import axios from 'axios';

// =============================================================================
// CONFIGURATION
// =============================================================================

/**
 * URL de base de l'API Django.
 * 
 * En DÉVELOPPEMENT : http://localhost:8000/api
 * En PRODUCTION    : L'URL de votre serveur (ex: https://api.monsite.com)
 * 
 * On utilise une variable d'environnement pour pouvoir changer facilement.
 */
const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api';

/**
 * Instance Axios configurée.
 * 
 * Toutes les requêtes utiliseront cette configuration :
 * - baseURL : Préfixe ajouté automatiquement à toutes les URLs
 * - headers : En-têtes envoyés avec chaque requête
 * - timeout : Temps max d'attente (10 secondes)
 */
const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
  timeout: 10000, // 10 secondes
});

// =============================================================================
// FONCTIONS API - PRODUITS
// =============================================================================

/**
 * Récupère la liste de tous les produits.
 * 
 * ENDPOINT: GET /api/produits/
 * 
 * @param {Object} params - Paramètres optionnels (search, ordering, page)
 * @returns {Promise<Array>} Liste des produits
 * 
 * EXEMPLE D'UTILISATION:
 * const produits = await getProduits();
 * const recherche = await getProduits({ search: 'iphone' });
 */
export const getProduits = async (params = {}) => {
  try {
    const response = await apiClient.get('/produits/', { params });
    return response.data;
  } catch (error) {
    console.error('Erreur lors de la récupération des produits:', error);
    throw error;
  }
};

/**
 * Récupère un produit par son ID.
 * 
 * ENDPOINT: GET /api/produits/{id}/
 * 
 * @param {number} id - L'identifiant du produit
 * @returns {Promise<Object>} Le produit détaillé
 * 
 * EXEMPLE:
 * const produit = await getProduit(1);
 */
export const getProduit = async (id) => {
  try {
    const response = await apiClient.get(`/produits/${id}/`);
    return response.data;
  } catch (error) {
    console.error(`Erreur lors de la récupération du produit ${id}:`, error);
    throw error;
  }
};

/**
 * Récupère les statistiques des produits.
 * 
 * ENDPOINT: GET /api/produits/stats/
 * 
 * @returns {Promise<Object>} Statistiques (total, prix moyen, stock total)
 */
export const getProduitsStats = async () => {
  try {
    const response = await apiClient.get('/produits/stats/');
    return response.data;
  } catch (error) {
    console.error('Erreur lors de la récupération des stats:', error);
    throw error;
  }
};

/**
 * Récupère les produits en stock uniquement.
 * 
 * ENDPOINT: GET /api/produits/en_stock/
 */
export const getProduitsEnStock = async () => {
  try {
    const response = await apiClient.get('/produits/en_stock/');
    return response.data;
  } catch (error) {
    console.error('Erreur lors de la récupération des produits en stock:', error);
    throw error;
  }
};

// =============================================================================
// FONCTIONS API - CATÉGORIES
// =============================================================================

/**
 * Récupère la liste de toutes les catégories.
 * 
 * ENDPOINT: GET /api/categories/
 * 
 * @returns {Promise<Array>} Liste des catégories
 */
export const getCategories = async () => {
  try {
    const response = await apiClient.get('/categories/');
    return response.data;
  } catch (error) {
    console.error('Erreur lors de la récupération des catégories:', error);
    throw error;
  }
};

/**
 * Récupère une catégorie et ses produits.
 * 
 * ENDPOINT: GET /api/categories/{id}/produits/
 * 
 * @param {number} id - L'identifiant de la catégorie
 * @returns {Promise<Array>} Liste des produits de la catégorie
 */
export const getProduitsByCategorie = async (id) => {
  try {
    const response = await apiClient.get(`/categories/${id}/produits/`);
    return response.data;
  } catch (error) {
    console.error(`Erreur lors de la récupération des produits de la catégorie ${id}:`, error);
    throw error;
  }
};

// =============================================================================
// FONCTIONS API - SANTÉ
// =============================================================================

/**
 * Vérifie que l'API est accessible.
 * 
 * ENDPOINT: GET /api/health/
 * 
 * @returns {Promise<Object>} Statut de l'API
 */
export const checkHealth = async () => {
  try {
    const response = await apiClient.get('/health/');
    return response.data;
  } catch (error) {
    console.error('API non accessible:', error);
    throw error;
  }
};

// =============================================================================
// EXPORT PAR DÉFAUT
// =============================================================================

// Export de l'instance axios pour des cas spéciaux
export default apiClient;
