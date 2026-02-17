"""
VIEWS (VUES) - api/views.py
===========================

Les Views traitent les requêtes HTTP et renvoient des réponses.

TYPES DE VIEWS:
---------------
1. APIView      : Vue basique, on écrit tout manuellement
2. ViewSet      : Regroupe plusieurs vues (list, create, retrieve, update, delete)
3. ModelViewSet : ViewSet automatique pour un modèle (le plus pratique !)

AVEC ModelViewSet, ON A AUTOMATIQUEMENT:
----------------------------------------
| Méthode HTTP | URL              | Action   | Description          |
|--------------|------------------|----------|----------------------|
| GET          | /produits/       | list     | Liste tous           |
| POST         | /produits/       | create   | Crée un nouveau      |
| GET          | /produits/1/     | retrieve | Détail de l'id 1     |
| PUT          | /produits/1/     | update   | Modifie entièrement  |
| PATCH        | /produits/1/     | partial  | Modifie partiellement|
| DELETE       | /produits/1/     | destroy  | Supprime             |
"""

from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Utilisateur, Categorie, Produit
from .serializers import (
    UtilisateurSerializer,
    CategorieSerializer,
    ProduitSerializer,
    ProduitDetailSerializer
)


# =============================================================================
# VIEWSET 1 : UTILISATEUR
# =============================================================================

class UtilisateurViewSet(viewsets.ModelViewSet):
    """
    API pour gérer les utilisateurs.
    
    ENDPOINTS AUTOMATIQUES:
    -----------------------
    GET    /api/utilisateurs/          → Liste tous les utilisateurs
    POST   /api/utilisateurs/          → Crée un utilisateur
    GET    /api/utilisateurs/{id}/     → Détail d'un utilisateur
    PUT    /api/utilisateurs/{id}/     → Modifie un utilisateur
    DELETE /api/utilisateurs/{id}/     → Supprime un utilisateur
    
    ENDPOINT PERSONNALISÉ:
    ----------------------
    GET    /api/utilisateurs/stats/    → Statistiques des utilisateurs
    """
    
    # Queryset : quelles données retourner par défaut
    # .all() = tous les utilisateurs
    queryset = Utilisateur.objects.all()
    
    # Quel serializer utiliser pour convertir les données
    serializer_class = UtilisateurSerializer
    
    # Activer la recherche et le tri
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    
    # Champs dans lesquels on peut chercher (GET /api/utilisateurs/?search=modou)
    search_fields = ['username', 'email', 'first_name', 'last_name']
    
    # Champs par lesquels on peut trier (GET /api/utilisateurs/?ordering=username)
    ordering_fields = ['date_joined', 'username']
    
    # Tri par défaut : plus récents en premier
    ordering = ['-date_joined']
    
    # -------------------------------------------------------------------------
    # ACTION PERSONNALISÉE : Statistiques
    # -------------------------------------------------------------------------
    
    @action(detail=False, methods=['get'])
    def stats(self, request):
        """
        GET /api/utilisateurs/stats/
        
        Retourne des statistiques sur les utilisateurs.
        
        DÉCORATEUR @action:
        - detail=False  : L'action s'applique à la collection (pas à un élément)
        - methods=['get']: Accepte seulement les requêtes GET
        """
        total = Utilisateur.objects.count()
        actifs = Utilisateur.objects.filter(is_active=True).count()
        
        return Response({
            'total_utilisateurs': total,
            'utilisateurs_actifs': actifs,
            'utilisateurs_inactifs': total - actifs
        })


# =============================================================================
# VIEWSET 2 : CATÉGORIE
# =============================================================================

class CategorieViewSet(viewsets.ModelViewSet):
    """
    API pour gérer les catégories de produits.
    
    ENDPOINTS AUTOMATIQUES:
    -----------------------
    GET    /api/categories/           → Liste toutes les catégories
    POST   /api/categories/           → Crée une catégorie
    GET    /api/categories/{id}/      → Détail d'une catégorie
    PUT    /api/categories/{id}/      → Modifie une catégorie
    DELETE /api/categories/{id}/      → Supprime une catégorie
    
    ENDPOINT PERSONNALISÉ:
    ----------------------
    GET    /api/categories/{id}/produits/ → Liste les produits de la catégorie
    """
    
    queryset = Categorie.objects.all()
    serializer_class = CategorieSerializer
    
    # Recherche par nom ou description
    filter_backends = [filters.SearchFilter]
    search_fields = ['nom', 'description']
    
    # -------------------------------------------------------------------------
    # ACTION PERSONNALISÉE : Produits d'une catégorie
    # -------------------------------------------------------------------------
    
    @action(detail=True, methods=['get'])
    def produits(self, request, pk=None):
        """
        GET /api/categories/{id}/produits/
        
        Liste tous les produits d'une catégorie spécifique.
        
        DÉCORATEUR @action:
        - detail=True : L'action s'applique à UN élément (pas à la collection)
                        C'est pourquoi on a {id} dans l'URL
        - pk          : L'identifiant de la catégorie (Primary Key)
        """
        # get_object() récupère la catégorie avec l'id fourni
        categorie = self.get_object()
        
        # categorie.produits = tous les produits liés (related_name='produits')
        produits = categorie.produits.filter(actif=True)
        
        # Serializer avec many=True car c'est une liste
        serializer = ProduitSerializer(produits, many=True)
        
        return Response(serializer.data)


# =============================================================================
# VIEWSET 3 : PRODUIT
# =============================================================================

class ProduitViewSet(viewsets.ModelViewSet):
    """
    API pour gérer les produits.
    
    ENDPOINTS AUTOMATIQUES:
    -----------------------
    GET    /api/produits/           → Liste tous les produits actifs
    POST   /api/produits/           → Crée un produit
    GET    /api/produits/{id}/      → Détail d'un produit (avec CategorieSerializer)
    PUT    /api/produits/{id}/      → Modifie un produit
    DELETE /api/produits/{id}/      → Supprime un produit
    
    ENDPOINTS PERSONNALISÉS:
    ------------------------
    GET    /api/produits/stats/     → Statistiques des produits
    GET    /api/produits/en_stock/  → Liste des produits en stock
    """
    
    # Seulement les produits actifs (actif=True)
    queryset = Produit.objects.filter(actif=True)
    
    serializer_class = ProduitSerializer
    
    # Recherche et tri
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['nom', 'description']
    ordering_fields = ['prix', 'date_creation', 'stock', 'nom']
    ordering = ['-date_creation']
    
    # -------------------------------------------------------------------------
    # MÉTHODE OVERRIDE : Choisir le serializer selon l'action
    # -------------------------------------------------------------------------
    
    def get_serializer_class(self):
        """
        Retourne le serializer approprié selon l'action.
        
        POURQUOI ?
        - Pour la LISTE (/api/produits/), on veut un serializer léger
        - Pour le DÉTAIL (/api/produits/1/), on veut toutes les infos
        """
        if self.action == 'retrieve':
            # Détail d'un produit → Serializer complet avec catégorie et vendeur
            return ProduitDetailSerializer
        # Liste et autres actions → Serializer léger
        return ProduitSerializer
    
    # -------------------------------------------------------------------------
    # ACTION PERSONNALISÉE : Statistiques
    # -------------------------------------------------------------------------
    
    @action(detail=False, methods=['get'])
    def stats(self, request):
        """
        GET /api/produits/stats/
        
        Retourne des statistiques sur les produits.
        """
        from django.db.models import Sum, Avg, Count
        
        # Agrégation : calculs sur plusieurs lignes
        stats = Produit.objects.filter(actif=True).aggregate(
            total_produits=Count('id'),       # COUNT(id)
            prix_moyen=Avg('prix'),           # AVG(prix)
            stock_total=Sum('stock')          # SUM(stock)
        )
        
        return Response({
            'total_produits': stats['total_produits'],
            'prix_moyen': round(stats['prix_moyen'] or 0, 2),
            'stock_total': stats['stock_total'] or 0,
            'produits_en_rupture': Produit.objects.filter(actif=True, stock=0).count()
        })
    
    # -------------------------------------------------------------------------
    # ACTION PERSONNALISÉE : Produits en stock
    # -------------------------------------------------------------------------
    
    @action(detail=False, methods=['get'])
    def en_stock(self, request):
        """
        GET /api/produits/en_stock/
        
        Liste seulement les produits qui sont en stock (stock > 0).
        """
        # stock__gt=0 signifie "stock greater than 0" (stock > 0)
        produits = Produit.objects.filter(actif=True, stock__gt=0)
        serializer = ProduitSerializer(produits, many=True)
        return Response(serializer.data)


# =============================================================================
# VIEWSET 4 : HEALTH CHECK (Vérification de santé)
# =============================================================================

class HealthCheckViewSet(viewsets.ViewSet):
    """
    Endpoint pour vérifier que l'API fonctionne.
    
    UTILITÉ:
    --------
    - Kubernetes utilise ce type d'endpoint pour savoir si l'app est en vie
    - Les load balancers l'utilisent pour router le trafic
    - Pour le monitoring de l'application
    
    ENDPOINT:
    ---------
    GET /api/health/ → Retourne le statut de l'API
    """
    
    def list(self, request):
        """
        GET /api/health/
        
        Retourne un statut "healthy" si l'API fonctionne.
        """
        return Response({
            'status': 'healthy',
            'service': 'ecommerce-api',
            'version': '1.0.0',
            'message': 'API fonctionne correctement !'
        })
