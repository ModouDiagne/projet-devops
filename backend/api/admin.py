"""
ADMINISTRATION DJANGO - api/admin.py
====================================

Ce fichier configure l'interface d'administration Django.
L'admin permet de gérer les données VISUELLEMENT sans écrire de code.

COMMENT ACCÉDER:
----------------
1. Créer un superuser : python manage.py createsuperuser
2. Lancer le serveur  : python manage.py runserver
3. Aller à           : http://localhost:8000/admin/
4. Se connecter avec les identifiants du superuser

PERSONNALISATION:
-----------------
Pour chaque modèle, on peut configurer :
- list_display    : Colonnes affichées dans la liste
- list_filter     : Filtres dans la barre latérale
- search_fields   : Champs recherchables
- list_editable   : Champs modifiables directement dans la liste
- ordering        : Tri par défaut
"""

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

# Importer nos modèles
from .models import Utilisateur, Categorie, Produit


# =============================================================================
# ADMIN 1 : UTILISATEUR
# =============================================================================

@admin.register(Utilisateur)
class UtilisateurAdmin(UserAdmin):
    """
    Configuration de l'admin pour le modèle Utilisateur.
    
    On hérite de UserAdmin qui fournit déjà une bonne interface
    pour gérer les utilisateurs (avec gestion des mots de passe, etc.)
    
    DÉCORATEUR @admin.register():
    -----------------------------
    Équivalent à : admin.site.register(Utilisateur, UtilisateurAdmin)
    Mais plus élégant !
    """
    
    # -------------------------------------------------------------------------
    # LISTE DES UTILISATEURS
    # -------------------------------------------------------------------------
    
    # Colonnes affichées dans la liste
    list_display = [
        'username',         # Nom d'utilisateur
        'email',            # Email
        'first_name',       # Prénom
        'last_name',        # Nom
        'telephone',        # Téléphone (notre champ)
        'is_active',        # Actif ?
        'is_staff',         # Staff ?
        'date_joined',      # Date d'inscription
    ]
    
    # Filtres dans la barre latérale droite
    list_filter = [
        'is_active',        # Filtrer par actif/inactif
        'is_staff',         # Filtrer par staff/non-staff
        'date_joined',      # Filtrer par date
    ]
    
    # Champs dans lesquels on peut chercher
    search_fields = [
        'username',
        'email',
        'first_name',
        'last_name',
        'telephone',
    ]
    
    # Tri par défaut : plus récents en premier
    ordering = ['-date_joined']
    
    # -------------------------------------------------------------------------
    # FORMULAIRE D'ÉDITION
    # -------------------------------------------------------------------------
    
    # fieldsets définit les sections du formulaire d'édition
    # On reprend ceux de UserAdmin et on ajoute nos champs
    fieldsets = UserAdmin.fieldsets + (
        # Nouvelle section pour nos champs personnalisés
        ('Informations supplémentaires', {
            'fields': ('telephone', 'adresse', 'date_naissance'),
            'description': 'Informations additionnelles sur l\'utilisateur',
        }),
    )
    
    # Champs affichés lors de la CRÉATION d'un utilisateur
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Informations supplémentaires', {
            'fields': ('telephone', 'adresse', 'date_naissance'),
        }),
    )


# =============================================================================
# ADMIN 2 : CATÉGORIE
# =============================================================================

@admin.register(Categorie)
class CategorieAdmin(admin.ModelAdmin):
    """
    Configuration de l'admin pour le modèle Categorie.
    """
    
    # Colonnes dans la liste
    list_display = [
        'nom',
        'description',
        'get_produits_count',   # Méthode personnalisée
        'date_creation',
    ]
    
    # Champs recherchables
    search_fields = ['nom', 'description']
    
    # Tri par défaut
    ordering = ['nom']
    
    # -------------------------------------------------------------------------
    # MÉTHODE PERSONNALISÉE : Nombre de produits
    # -------------------------------------------------------------------------
    
    @admin.display(description='Nombre de produits')
    def get_produits_count(self, obj):
        """
        Affiche le nombre de produits dans cette catégorie.
        
        @admin.display() configure l'affichage :
        - description : Titre de la colonne
        """
        return obj.produits.filter(actif=True).count()


# =============================================================================
# ADMIN 3 : PRODUIT
# =============================================================================

@admin.register(Produit)
class ProduitAdmin(admin.ModelAdmin):
    """
    Configuration de l'admin pour le modèle Produit.
    """
    
    # -------------------------------------------------------------------------
    # LISTE DES PRODUITS
    # -------------------------------------------------------------------------
    
    list_display = [
        'nom',
        'prix',
        'stock',
        'categorie',
        'vendeur',
        'actif',
        'en_stock_display',     # Méthode personnalisée
        'date_creation',
    ]
    
    # Filtres dans la barre latérale
    list_filter = [
        'actif',                # Filtrer par actif/inactif
        'categorie',            # Filtrer par catégorie
        'date_creation',        # Filtrer par date
    ]
    
    # Champs recherchables
    search_fields = ['nom', 'description']
    
    # Champs modifiables DIRECTEMENT dans la liste (sans ouvrir le formulaire)
    list_editable = ['actif', 'stock', 'prix']
    
    # Tri par défaut
    ordering = ['-date_creation']
    
    # Nombre d'éléments par page
    list_per_page = 20
    
    # -------------------------------------------------------------------------
    # FORMULAIRE D'ÉDITION
    # -------------------------------------------------------------------------
    
    # Organisation du formulaire en sections
    fieldsets = (
        ('Informations de base', {
            'fields': ('nom', 'description', 'image_url'),
        }),
        ('Prix et Stock', {
            'fields': ('prix', 'stock'),
        }),
        ('Classification', {
            'fields': ('categorie', 'vendeur'),
        }),
        ('Statut', {
            'fields': ('actif',),
            'description': 'Désactiver pour masquer le produit du catalogue',
        }),
    )
    
    # Champs en lecture seule
    readonly_fields = ['date_creation', 'date_modification']
    
    # -------------------------------------------------------------------------
    # MÉTHODES PERSONNALISÉES
    # -------------------------------------------------------------------------
    
    @admin.display(description='En stock ?', boolean=True)
    def en_stock_display(self, obj):
        """
        Affiche une icône ✓ ou ✗ selon si le produit est en stock.
        
        boolean=True : Affiche une icône au lieu de True/False
        """
        return obj.en_stock


# =============================================================================
# PERSONNALISATION DU SITE ADMIN
# =============================================================================

# Titre dans l'onglet du navigateur
admin.site.site_title = "E-Commerce Admin"

# Titre en haut de la page
admin.site.site_header = "Administration E-Commerce"

# Texte sur la page d'accueil de l'admin
admin.site.index_title = "Gestion de la boutique"
