/**
 * COMPOSANT APP - src/App.jsx
 * ============================
 * 
 * Composant principal de l'application (racine).
 * Il assemble tous les autres composants.
 * 
 * STRUCTURE:
 * ----------
 * <App>
 *   ├── <Header />       → En-tête avec navigation
 *   ├── <main>
 *   │   └── <ProductList /> → Liste des produits
 *   └── <footer />       → Pied de page
 * </App>
 */

import Header from './components/Header';
import ProductList from './components/ProductList';
import './App.css';

function App() {
  return (
    <div className="app">
      {/* En-tête */}
      <Header />
      
      {/* Contenu principal */}
      <main className="main-content">
        <ProductList />
      </main>
      
      {/* Pied de page */}
      <footer className="footer">
        <p>
          🚀 Projet DevOps - Master Systèmes d'Information
        </p>
        <p>
          React + Django + Docker + Kubernetes
        </p>
      </footer>
    </div>
  );
}

export default App;

