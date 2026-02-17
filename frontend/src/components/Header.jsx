/**
 * COMPOSANT HEADER - src/components/Header.jsx
 * =============================================
 * 
 * L'en-tête de l'application, affiché sur toutes les pages.
 * 
 * CONCEPTS REACT:
 * ---------------
 * - Composant fonctionnel : Une fonction qui retourne du JSX
 * - JSX : Syntaxe qui ressemble à HTML mais c'est du JavaScript
 * - CSS Modules ou classes : Pour le style
 */

import './Header.css';

/**
 * Composant Header.
 * 
 * C'est un composant "stateless" (sans état) car il ne gère pas de données.
 * Il affiche simplement du contenu statique.
 */
function Header() {
  return (
    <header className="header">
      {/* Container pour centrer le contenu */}
      <div className="header-container">
        
        {/* Logo / Titre */}
        <div className="header-logo">
          <h1>🛒 E-Commerce DevOps</h1>
        </div>
        
        {/* Navigation */}
        <nav className="header-nav">
          <a href="#produits" className="nav-link">Produits</a>
          <a href="#categories" className="nav-link">Catégories</a>
          <a href="#stats" className="nav-link">Statistiques</a>
        </nav>
        
      </div>
    </header>
  );
}

// Export du composant pour pouvoir l'utiliser ailleurs
// import Header from './components/Header';
export default Header;
