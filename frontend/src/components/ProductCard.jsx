/**
 * COMPOSANT PRODUCT CARD - src/components/ProductCard.jsx
 * ========================================================
 * 
 * Affiche UN produit sous forme de carte.
 * Réutilisable : on l'appelle plusieurs fois avec des données différentes.
 * 
 * CONCEPT CLÉ: PROPS (Propriétés)
 * --------------------------------
 * Les props sont des données passées du parent vers l'enfant.
 * 
 * EXEMPLE D'UTILISATION:
 * <ProductCard 
 *   produit={{ id: 1, nom: "iPhone", prix: 850000 }} 
 * />
 * 
 * Le composant reçoit ces données via le paramètre `props`.
 */

import './ProductCard.css';

/**
 * Composant ProductCard.
 * 
 * @param {Object} props - Les propriétés du composant
 * @param {Object} props.produit - L'objet produit à afficher
 */
function ProductCard({ produit }) {
  /**
   * DESTRUCTURATION:
   * Au lieu de : props.produit, on écrit { produit }
   * C'est plus court et plus lisible.
   */
  
  /**
   * Formate un nombre en prix avec séparateurs de milliers.
   * 850000 → "850 000 FCFA"
   */
  const formatPrix = (prix) => {
    return new Intl.NumberFormat('fr-FR').format(prix) + ' FCFA';
  };
  
  return (
    <div className="product-card">
      {/* Image du produit */}
      <div className="product-image">
        {produit.image_url ? (
          <img 
            src={produit.image_url} 
            alt={produit.nom}
            onError={(e) => {
              // Si l'image ne charge pas, afficher un placeholder
              e.target.src = 'https://via.placeholder.com/300x200?text=Image+non+disponible';
            }}
          />
        ) : (
          <div className="image-placeholder">
            📦 Pas d'image
          </div>
        )}
        
        {/* Badge de stock */}
        <span className={`stock-badge ${produit.en_stock ? 'in-stock' : 'out-of-stock'}`}>
          {produit.en_stock ? `✓ En stock (${produit.stock})` : '✗ Rupture'}
        </span>
      </div>
      
      {/* Informations du produit */}
      <div className="product-info">
        {/* Catégorie */}
        {produit.categorie_nom && (
          <span className="product-category">{produit.categorie_nom}</span>
        )}
        
        {/* Nom du produit */}
        <h3 className="product-name">{produit.nom}</h3>
        
        {/* Description (tronquée à 100 caractères) */}
        <p className="product-description">
          {produit.description.length > 100 
            ? produit.description.substring(0, 100) + '...' 
            : produit.description
          }
        </p>
        
        {/* Prix */}
        <div className="product-price">
          {formatPrix(produit.prix)}
        </div>
        
        {/* Bouton d'action */}
        <button 
          className="product-button"
          disabled={!produit.en_stock}
        >
          {produit.en_stock ? '🛒 Ajouter au panier' : 'Indisponible'}
        </button>
      </div>
    </div>
  );
}

export default ProductCard;
