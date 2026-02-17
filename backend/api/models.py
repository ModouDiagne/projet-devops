"""
MODÈLES DE DONNÉES - api/models.py
==================================

Ce fichier définit la STRUCTURE de nos données.
Chaque classe = une table dans la base de données.
Chaque attribut = une colonne dans la table.

TABLES CRÉÉES:
- Utilisateur : Les utilisateurs de l'application
- Categorie   : Les catégories de produits (Électronique, Vêtements, etc.)
- Produit     : Les produits à vendre
"""

from django.db import models
from django.contrib.auth.models import AbstractUser


# =============================================================================
# MODÈLE 1 : UTILISATEUR
# =============================================================================

class Utilisateur(AbstractUser):
    """
    Modèle Utilisateur personnalisé.
    
    HÉRITAGE:
    ---------
    On hérite de AbstractUser qui fournit DÉJÀ ces champs :
    
    | Champ        | Type     | Description                    |
    |--------------|----------|--------------------------------|
    | id           | Integer  | Identifiant unique (auto)      |
    | username     | String   | Nom d'utilisateur (obligatoire)|
    | password     | String   | Mot de passe (hashé)           |
    | email        | String   | Adresse email                  |
    | first_name   | String   | Prénom                         |
    | last_name    | String   | Nom de famille                 |
    | is_active    | Boolean  | Compte actif ?                 |
    | is_staff     | Boolean  | Accès à l'admin ?              |
    | is_superuser | Boolean  | Tous les droits ?              |
    | date_joined  | DateTime | Date d'inscription             |
    | last_login   | DateTime | Dernière connexion             |
    
    On AJOUTE nos propres champs ci-dessous.
    """
    
    # -------------------------------------------------------------------------
    # CHAMPS PERSONNALISÉS
    # -------------------------------------------------------------------------
    
    telephone = models.CharField(
        max_length=20,          # Maximum 20 caractères
        blank=True,             # Peut être vide dans les formulaires
        null=True,              # Peut être NULL en base de données
        help_text="Numéro de téléphone (ex: +221 77 123 45 67)"
    )
    
    adresse = models.TextField(
        blank=True,
        null=True,
        help_text="Adresse postale complète"
    )
    
    date_naissance = models.DateField(
        blank=True,
        null=True,
        help_text="Date de naissance (format: AAAA-MM-JJ)"
    )
    
    # -------------------------------------------------------------------------
    # META : Options du modèle
    # -------------------------------------------------------------------------
    
    class Meta:
        verbose_name = "Utilisateur"              # Nom singulier dans l'admin
        verbose_name_plural = "Utilisateurs"      # Nom pluriel dans l'admin
    
    # -------------------------------------------------------------------------
    # MÉTHODES
    # -------------------------------------------------------------------------
    
    def __str__(self):
        """
        Représentation textuelle de l'utilisateur.
        Appelée quand on fait print(utilisateur) ou dans l'admin.
        """
        return f"{self.username} ({self.email})"


# =============================================================================
# MODÈLE 2 : CATÉGORIE
# =============================================================================

class Categorie(models.Model):
    """
    Catégorie de produits.
    
    Exemples : Électronique, Vêtements, Maison, Sports, etc.
    
    UTILITÉ:
    --------
    Permet d'organiser les produits par type.
    Un produit appartient à UNE catégorie.
    Une catégorie peut avoir PLUSIEURS produits.
    """
    
    nom = models.CharField(
        max_length=100,
        unique=True,            # Pas de doublons : chaque nom est unique
        help_text="Nom de la catégorie"
    )
    
    description = models.TextField(
        blank=True,
        null=True,
        help_text="Description de la catégorie"
    )
    
    # auto_now_add=True : La date est automatiquement remplie à la création
    date_creation = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Catégorie"
        verbose_name_plural = "Catégories"
        ordering = ['nom']      # Tri par nom par défaut (A → Z)
    
    def __str__(self):
        return self.nom


# =============================================================================
# MODÈLE 3 : PRODUIT
# =============================================================================

class Produit(models.Model):
    """
    Un produit dans notre e-commerce.
    
    RELATIONS:
    ----------
    - categorie : ForeignKey vers Categorie (plusieurs produits → une catégorie)
    - vendeur   : ForeignKey vers Utilisateur (plusieurs produits → un vendeur)
    
    SCHÉMA DES RELATIONS:
    
        Utilisateur ──────┐
             │            │
             │ vend       │
             ▼            │
        ┌─────────┐       │
        │ Produit │◄──────┘
        └─────────┘
             │
             │ appartient à
             ▼
        ┌───────────┐
        │ Categorie │
        └───────────┘
    """
    
    # -------------------------------------------------------------------------
    # INFORMATIONS DE BASE
    # -------------------------------------------------------------------------
    
    nom = models.CharField(
        max_length=200,
        help_text="Nom du produit"
    )
    
    description = models.TextField(
        help_text="Description détaillée du produit"
    )
    
    # DecimalField : pour les prix (précis, pas d'erreurs d'arrondi)
    # max_digits=10, decimal_places=2 → permet jusqu'à 99999999.99
    prix = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text="Prix en FCFA (ex: 15000.00)"
    )
    
    # PositiveIntegerField : entier >= 0
    stock = models.PositiveIntegerField(
        default=0,              # Valeur par défaut : 0
        help_text="Quantité disponible en stock"
    )
    
    # URLField : valide que c'est une URL correcte
    image_url = models.URLField(
        blank=True,
        null=True,
        help_text="URL de l'image du produit"
    )
    
    # -------------------------------------------------------------------------
    # RELATIONS (ForeignKey)
    # -------------------------------------------------------------------------
    
    # ForeignKey = Relation "plusieurs-à-un"
    # Un produit a UNE catégorie, une catégorie a PLUSIEURS produits
    categorie = models.ForeignKey(
        Categorie,                      # Modèle cible
        on_delete=models.SET_NULL,      # Si catégorie supprimée → produit.categorie = NULL
        null=True,
        blank=True,
        related_name='produits',        # Permet : categorie.produits.all()
        help_text="Catégorie du produit"
    )
    
    # Relation vers le vendeur (Utilisateur)
    vendeur = models.ForeignKey(
        Utilisateur,
        on_delete=models.SET_NULL,      # Si vendeur supprimé → produit.vendeur = NULL
        null=True,
        blank=True,
        related_name='produits',        # Permet : utilisateur.produits.all()
        help_text="Vendeur du produit"
    )
    
    # -------------------------------------------------------------------------
    # STATUT ET DATES
    # -------------------------------------------------------------------------
    
    actif = models.BooleanField(
        default=True,
        help_text="Produit visible dans le catalogue ?"
    )
    
    # auto_now_add : date remplie automatiquement à la CRÉATION
    date_creation = models.DateTimeField(auto_now_add=True)
    
    # auto_now : date mise à jour automatiquement à chaque SAUVEGARDE
    date_modification = models.DateTimeField(auto_now=True)
    
    # -------------------------------------------------------------------------
    # META
    # -------------------------------------------------------------------------
    
    class Meta:
        verbose_name = "Produit"
        verbose_name_plural = "Produits"
        ordering = ['-date_creation']   # Plus récents en premier (- = descendant)
    
    # -------------------------------------------------------------------------
    # MÉTHODES
    # -------------------------------------------------------------------------
    
    def __str__(self):
        return f"{self.nom} - {self.prix} FCFA"
    
    @property
    def en_stock(self):
        """
        Propriété calculée : retourne True si le produit est en stock.
        
        USAGE:
            produit = Produit.objects.get(id=1)
            if produit.en_stock:
                print("Disponible !")
        
        @property permet d'appeler la méthode comme un attribut (sans parenthèses)
        """
        return self.stock > 0
