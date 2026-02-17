"""
SERIALIZERS - api/serializers.py
================================

Les Serializers convertissent les données entre :
- Objets Python (côté Django) 
- JSON (côté API/Frontend)

ANALOGIE:
---------
Imaginez un traducteur français ↔ anglais :
- Serialize   = Français → Anglais (Python → JSON)
- Deserialize = Anglais → Français (JSON → Python)

TYPES DE SERIALIZERS:
---------------------
- Serializer        : Création manuelle de chaque champ
- ModelSerializer   : Génération automatique depuis un modèle (plus simple !)
"""

from rest_framework import serializers
from .models import Utilisateur, Categorie, Produit


# =============================================================================
# SERIALIZER 1 : UTILISATEUR
# =============================================================================

class UtilisateurSerializer(serializers.ModelSerializer):
    """
    Serializer pour le modèle Utilisateur.
    
    ModelSerializer génère automatiquement les champs depuis le modèle.
    On a juste besoin de spécifier :
    - model : quel modèle utiliser
    - fields : quels champs inclure
    
    SÉCURITÉ:
    ---------
    Le mot de passe est en 'write_only' : on peut l'envoyer pour créer un compte,
    mais il n'est JAMAIS renvoyé dans les réponses (pour la sécurité).
    """
    
    # Champ personnalisé : write_only = n'apparaît pas dans les réponses
    password = serializers.CharField(
        write_only=True,        # Jamais renvoyé dans la réponse JSON
        required=False,         # Pas obligatoire pour les mises à jour
        style={'input_type': 'password'}  # Masqué dans l'interface DRF
    )
    
    class Meta:
        model = Utilisateur     # Modèle source
        
        # Liste des champs à inclure dans le JSON
        fields = [
            'id',               # Identifiant (lecture seule)
            'username',         # Nom d'utilisateur
            'email',            # Email
            'password',         # Mot de passe (écriture seule)
            'first_name',       # Prénom
            'last_name',        # Nom
            'telephone',        # Téléphone (notre champ personnalisé)
            'adresse',          # Adresse (notre champ personnalisé)
            'date_naissance',   # Date de naissance (notre champ personnalisé)
            'date_joined',      # Date d'inscription (lecture seule)
            'is_active',        # Compte actif ?
        ]
        
        # Champs en lecture seule (non modifiables via l'API)
        read_only_fields = ['id', 'date_joined']
    
    def create(self, validated_data):
        """
        Méthode appelée lors de la CRÉATION d'un utilisateur (POST).
        
        IMPORTANT: On utilise set_password() pour HASHER le mot de passe.
        Ne JAMAIS stocker un mot de passe en clair !
        
        PROCESSUS:
        1. Extraire le mot de passe des données
        2. Créer l'utilisateur sans le mot de passe
        3. Hasher et définir le mot de passe
        4. Sauvegarder
        """
        # pop() retire le mot de passe des données et le retourne
        password = validated_data.pop('password', None)
        
        # Créer l'utilisateur avec les autres champs
        utilisateur = Utilisateur(**validated_data)
        
        # Hasher le mot de passe (TRÈS IMPORTANT pour la sécurité)
        if password:
            utilisateur.set_password(password)  # Hash automatique
        
        # Sauvegarder en base de données
        utilisateur.save()
        
        return utilisateur
    
    def update(self, instance, validated_data):
        """
        Méthode appelée lors de la MISE À JOUR d'un utilisateur (PUT/PATCH).
        
        PARAMÈTRES:
        - instance      : L'utilisateur existant à modifier
        - validated_data: Les nouvelles données validées
        """
        # Extraire le mot de passe s'il est fourni
        password = validated_data.pop('password', None)
        
        # Mettre à jour les autres champs
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        
        # Mettre à jour le mot de passe s'il est fourni
        if password:
            instance.set_password(password)
        
        instance.save()
        return instance


# =============================================================================
# SERIALIZER 2 : CATÉGORIE
# =============================================================================

class CategorieSerializer(serializers.ModelSerializer):
    """
    Serializer pour le modèle Categorie.
    
    CHAMP CALCULÉ:
    --------------
    'produits_count' est un champ qui n'existe pas dans le modèle.
    On le calcule avec SerializerMethodField().
    """
    
    # Champ calculé : nombre de produits dans cette catégorie
    produits_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Categorie
        fields = [
            'id',
            'nom',
            'description',
            'date_creation',
            'produits_count',   # Champ calculé (pas dans le modèle)
        ]
        read_only_fields = ['id', 'date_creation']
    
    def get_produits_count(self, obj):
        """
        Méthode pour calculer produits_count.
        
        CONVENTION: Pour un champ 'xxx', la méthode doit s'appeler 'get_xxx'.
        
        PARAMÈTRE:
        - obj : L'instance de Categorie en cours de serialization
        
        RETOURNE:
        Le nombre de produits actifs dans cette catégorie.
        """
        # obj.produits = tous les produits liés (grâce à related_name='produits')
        # .filter(actif=True) = seulement les produits actifs
        # .count() = compter le nombre
        return obj.produits.filter(actif=True).count()


# =============================================================================
# SERIALIZER 3 : PRODUIT
# =============================================================================

class ProduitSerializer(serializers.ModelSerializer):
    """
    Serializer pour le modèle Produit.
    
    CHAMPS DE RELATION:
    -------------------
    Par défaut, une ForeignKey affiche juste l'ID (ex: categorie: 1).
    On ajoute des champs pour afficher aussi le NOM :
    - categorie_nom   : Le nom de la catégorie
    - vendeur_username: Le username du vendeur
    
    CHAMP PROPRIÉTÉ:
    ----------------
    'en_stock' est une @property du modèle, on peut l'inclure directement.
    """
    
    # Champs pour afficher les infos des relations (lecture seule)
    # source='categorie.nom' = va chercher categorie → nom
    categorie_nom = serializers.CharField(
        source='categorie.nom',
        read_only=True
    )
    
    vendeur_username = serializers.CharField(
        source='vendeur.username',
        read_only=True
    )
    
    # Inclure la propriété @property du modèle
    en_stock = serializers.BooleanField(read_only=True)
    
    class Meta:
        model = Produit
        fields = [
            # Identifiant
            'id',
            
            # Informations de base
            'nom',
            'description',
            'prix',
            'stock',
            'image_url',
            
            # Relations (IDs pour écriture)
            'categorie',        # ID de la catégorie (pour POST/PUT)
            'vendeur',          # ID du vendeur (pour POST/PUT)
            
            # Relations (noms pour lecture)
            'categorie_nom',    # Nom de la catégorie (lecture seule)
            'vendeur_username', # Username du vendeur (lecture seule)
            
            # Statut
            'actif',
            'en_stock',         # Propriété calculée
            
            # Dates
            'date_creation',
            'date_modification',
        ]
        read_only_fields = ['id', 'date_creation', 'date_modification']


# =============================================================================
# SERIALIZER 4 : PRODUIT DÉTAILLÉ
# =============================================================================

class ProduitDetailSerializer(ProduitSerializer):
    """
    Serializer détaillé pour un produit unique.
    
    HÉRITAGE:
    ---------
    Hérite de ProduitSerializer et REMPLACE les champs de relation
    pour inclure TOUTES les infos de la catégorie et du vendeur.
    
    USAGE:
    - Liste des produits → ProduitSerializer (léger)
    - Détail d'un produit → ProduitDetailSerializer (complet)
    """
    
    # Remplacer les champs de relation par les serializers complets
    categorie = CategorieSerializer(read_only=True)
    vendeur = UtilisateurSerializer(read_only=True)
    
    # Pas besoin de redéfinir Meta, on hérite de ProduitSerializer
