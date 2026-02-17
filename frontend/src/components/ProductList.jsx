/**
 * COMPOSANT PRODUCT LIST - src/components/ProductList.jsx
 * ========================================================
 * 
 * Affiche la liste de tous les produits.
 * C'est ici qu'on fait l'appel API pour récupérer les données.
 * 
 * CONCEPTS CLÉS:
 * --------------
 * 
 * 1. useState : Gère l'ÉTAT du composant (données qui changent)
 *    const [produits, setProduits] = useState([]);
 *    - produits : La valeur actuelle
 *    - setProduits : Fonction pour modifier la valeur
 *    - useState([]) : Valeur initiale (tableau vide)
 * 
 * 2. useEffect : Exécute du code au "montage" du composant
 *    useEffect(() => {
 *      // Ce code s'exécute quand le composant apparaît
 *    }, []);
 *    - [] = "tableau de dépendances" vide = exécuter UNE SEULE FOIS
 * 
 * 3. Rendu conditionnel : Afficher différent contenu selon l'état
 *    {loading ? <p>Chargement...</p> : <Liste />}
 */

import { useState, useEffect } from 'react';
import { getProduits, getCategories } from '../services/api';
import ProductCard from './ProductCard';
import './ProductList.css';

function ProductList() {
  // ============================================================================
  // ÉTAT DU COMPOSANT
  // ============================================================================
  
  /**
   * État : Liste des produits
   * Initialisé à un tableau vide car on n'a pas encore les données.
   */
  const [produits, setProduits] = useState([]);
  
  /**
   * État : Liste des catégories (pour le filtre)
   */
  const [categories, setCategories] = useState([]);
  
  /**
   * État : Chargement en cours ?
   * true pendant qu'on attend la réponse de l'API.
   */
  const [loading, setLoading] = useState(true);
  
  /**
   * État : Message d'erreur
   * null si tout va bien, sinon contient le message d'erreur.
   */
  const [error, setError] = useState(null);
  
  /**
   * État : Recherche
   * Le texte tapé dans la barre de recherche.
   */
  const [recherche, setRecherche] = useState('');
  
  /**
   * État : Catégorie sélectionnée pour filtrer
   */
  const [categorieFiltre, setCategorieFiltre] = useState('');
  
  // ============================================================================
  // EFFET : Chargement des données au montage
  // ============================================================================
  
  /**
   * useEffect avec [] vide = s'exécute UNE SEULE FOIS au montage.
   * 
   * FLUX:
   * 1. Composant s'affiche → loading=true
   * 2. useEffect se déclenche
   * 3. On appelle l'API
   * 4. On reçoit les données → on met à jour l'état
   * 5. loading=false → le composant se re-render avec les données
   */
  useEffect(() => {
    // Fonction async car on utilise await
    const fetchData = async () => {
      try {
        setLoading(true);
        setError(null);
        
        // Appels API en parallèle avec Promise.all
        const [produitsData, categoriesData] = await Promise.all([
          getProduits(),
          getCategories()
        ]);
        
        // Mettre à jour l'état avec les données reçues
        // L'API peut retourner { results: [...] } ou directement [...]
        setProduits(produitsData.results || produitsData);
        setCategories(categoriesData.results || categoriesData);
        
      } catch (err) {
        // En cas d'erreur, on stocke le message
        setError('Impossible de charger les produits. Vérifiez que le serveur Django est lancé.');
        console.error('Erreur:', err);
        
      } finally {
        // Dans tous les cas, on arrête le chargement
        setLoading(false);
      }
    };
    
    fetchData();
  }, []); // [] = exécuter au montage uniquement
  
  // ============================================================================
  // FILTRAGE DES PRODUITS
  // ============================================================================
  
  /**
   * Filtre les produits selon la recherche et la catégorie.
   * 
   * .filter() crée un nouveau tableau avec les éléments qui passent le test.
   */
  const produitsFiltres = produits.filter(produit => {
    // Filtre par recherche (nom ou description)
    const matchRecherche = recherche === '' || 
      produit.nom.toLowerCase().includes(recherche.toLowerCase()) ||
      produit.description.toLowerCase().includes(recherche.toLowerCase());
    
    // Filtre par catégorie
    const matchCategorie = categorieFiltre === '' || 
      produit.categorie === parseInt(categorieFiltre);
    
    return matchRecherche && matchCategorie;
  });
  
  // ============================================================================
  // RENDU CONDITIONNEL
  // ============================================================================
  
  // Si chargement en cours
  if (loading) {
    return (
      <div className="loading-container">
        <div className="loading-spinner"></div>
        <p>Chargement des produits...</p>
      </div>
    );
  }
  
  // Si erreur
  if (error) {
    return (
      <div className="error-container">
        <p className="error-message">❌ {error}</p>
        <button onClick={() => window.location.reload()}>
          Réessayer
        </button>
      </div>
    );
  }
  
  // ============================================================================
  // RENDU PRINCIPAL
  // ============================================================================
  
  return (
    <section id="produits" className="product-list-section">
      {/* Titre */}
      <h2 className="section-title">Nos Produits</h2>
      
      {/* Barre de filtres */}
      <div className="filters-bar">
        {/* Recherche */}
        <div className="search-box">
          <input
            type="text"
            placeholder="🔍 Rechercher un produit..."
            value={recherche}
            onChange={(e) => setRecherche(e.target.value)}
          />
        </div>
        
        {/* Filtre par catégorie */}
        <div className="category-filter">
          <select
            value={categorieFiltre}
            onChange={(e) => setCategorieFiltre(e.target.value)}
          >
            <option value="">Toutes les catégories</option>
            {categories.map(cat => (
              <option key={cat.id} value={cat.id}>
                {cat.nom}
              </option>
            ))}
          </select>
        </div>
        
        {/* Compteur de résultats */}
        <div className="results-count">
          {produitsFiltres.length} produit{produitsFiltres.length > 1 ? 's' : ''} trouvé{produitsFiltres.length > 1 ? 's' : ''}
        </div>
      </div>
      
      {/* Grille de produits */}
      {produitsFiltres.length > 0 ? (
        <div className="products-grid">
          {/*
            .map() transforme chaque produit en composant ProductCard.
            
            IMPORTANT: key={produit.id}
            React a besoin d'une clé unique pour chaque élément de liste
            afin d'optimiser les re-renders.
          */}
          {produitsFiltres.map(produit => (
            <ProductCard key={produit.id} produit={produit} />
          ))}
        </div>
      ) : (
        <div className="no-results">
          <p>😕 Aucun produit ne correspond à votre recherche.</p>
          <button onClick={() => { setRecherche(''); setCategorieFiltre(''); }}>
            Réinitialiser les filtres
          </button>
        </div>
      )}
    </section>
  );
}

export default ProductList;
