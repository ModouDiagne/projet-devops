"""
COMMANDE SEED_DATA - Peupler la base avec des données de test
=============================================================

USAGE:
------
python manage.py seed_data

DESCRIPTION:
------------
Cette commande crée automatiquement :
- 4 catégories de produits
- 1 utilisateur vendeur de test
- 10 produits variés avec prix et stocks

C'est utile pour :
- Tester l'API sans créer les données manuellement
- Avoir des données réalistes pour le frontend
- Faire des démos

STRUCTURE D'UNE COMMANDE DJANGO:
--------------------------------
- La classe doit s'appeler Command
- Elle doit hériter de BaseCommand
- La méthode handle() contient la logique
"""

from django.core.management.base import BaseCommand
from api.models import Utilisateur, Categorie, Produit


class Command(BaseCommand):
    """
    Commande pour peupler la base de données avec des données de test.
    """
    
    # Description affichée quand on fait: python manage.py help seed_data
    help = 'Peuple la base de données avec des catégories, utilisateurs et produits de test'
    
    def handle(self, *args, **options):
        """
        Méthode principale exécutée quand on lance la commande.
        
        self.stdout.write() : Affiche du texte dans le terminal
        self.style.SUCCESS() : Colore le texte en vert
        self.style.WARNING() : Colore le texte en jaune
        self.style.ERROR() : Colore le texte en rouge
        """
        
        self.stdout.write("\n" + "="*60)
        self.stdout.write(self.style.WARNING("  CRÉATION DES DONNÉES DE TEST"))
        self.stdout.write("="*60 + "\n")
        
        # ---------------------------------------------------------------------
        # ÉTAPE 1 : Créer les catégories
        # ---------------------------------------------------------------------
        
        self.stdout.write("\n📁 Création des catégories...")
        
        categories_data = [
            {
                'nom': 'Électronique',
                'description': 'Smartphones, ordinateurs, tablettes et accessoires high-tech'
            },
            {
                'nom': 'Vêtements',
                'description': 'Mode homme et femme : t-shirts, jeans, robes, chaussures'
            },
            {
                'nom': 'Maison & Décoration',
                'description': 'Meubles, décoration, équipements pour la maison'
            },
            {
                'nom': 'Sports & Loisirs',
                'description': 'Équipements sportifs, jeux, activités de plein air'
            },
        ]
        
        categories = {}
        for cat_data in categories_data:
            # get_or_create : Récupère si existe, crée sinon
            # Retourne un tuple : (objet, created_boolean)
            categorie, created = Categorie.objects.get_or_create(
                nom=cat_data['nom'],
                defaults={'description': cat_data['description']}
            )
            categories[cat_data['nom']] = categorie
            
            if created:
                self.stdout.write(f"   ✅ Créée : {categorie.nom}")
            else:
                self.stdout.write(f"   ⏭️  Existe déjà : {categorie.nom}")
        
        # ---------------------------------------------------------------------
        # ÉTAPE 2 : Créer un utilisateur vendeur
        # ---------------------------------------------------------------------
        
        self.stdout.write("\n👤 Création de l'utilisateur vendeur...")
        
        vendeur, created = Utilisateur.objects.get_or_create(
            username='vendeur_demo',
            defaults={
                'email': 'vendeur@ecommerce.sn',
                'first_name': 'Mamadou',
                'last_name': 'Diallo',
                'telephone': '+221 77 123 45 67',
                'adresse': 'Dakar, Sénégal',
                'is_active': True,
            }
        )
        
        if created:
            # Définir un mot de passe pour le vendeur
            vendeur.set_password('vendeur123')
            vendeur.save()
            self.stdout.write(f"   ✅ Créé : {vendeur.username} (mot de passe: vendeur123)")
        else:
            self.stdout.write(f"   ⏭️  Existe déjà : {vendeur.username}")
        
        # ---------------------------------------------------------------------
        # ÉTAPE 3 : Créer les produits
        # ---------------------------------------------------------------------
        
        self.stdout.write("\n📦 Création des produits...")
        
        produits_data = [
            # Électronique
            {
                'nom': 'iPhone 15 Pro Max',
                'description': 'Le dernier smartphone Apple avec puce A17 Pro, écran Super Retina XDR 6.7 pouces, et système de caméra pro.',
                'prix': 850000,
                'stock': 15,
                'categorie': 'Électronique',
                'image_url': 'https://picsum.photos/seed/iphone/400/300'
            },
            {
                'nom': 'Samsung Galaxy S24 Ultra',
                'description': 'Smartphone Samsung avec Galaxy AI, S Pen intégré, écran Dynamic AMOLED 2X et caméra 200MP.',
                'prix': 750000,
                'stock': 20,
                'categorie': 'Électronique',
                'image_url': 'https://picsum.photos/seed/samsung/400/300'
            },
            {
                'nom': 'MacBook Pro M3 14"',
                'description': 'Ordinateur portable Apple avec puce M3 Pro, 18Go RAM, 512Go SSD. Parfait pour les professionnels.',
                'prix': 1200000,
                'stock': 8,
                'categorie': 'Électronique',
                'image_url': 'https://picsum.photos/seed/macbook/400/300'
            },
            
            # Vêtements
            {
                'nom': 'T-shirt Premium Coton Bio',
                'description': 'T-shirt 100% coton biologique, coupe moderne, disponible en plusieurs couleurs. Confortable et durable.',
                'prix': 15000,
                'stock': 100,
                'categorie': 'Vêtements',
                'image_url': 'https://picsum.photos/seed/tshirt/400/300'
            },
            {
                'nom': 'Jean Slim Fit Homme',
                'description': 'Jean coupe slim, denim stretch confortable. Taille haute, look moderne et élégant.',
                'prix': 35000,
                'stock': 50,
                'categorie': 'Vêtements',
                'image_url': 'https://picsum.photos/seed/jean/400/300'
            },
            {
                'nom': 'Sneakers Sport Classic',
                'description': 'Chaussures de sport polyvalentes, semelle amortissante, design épuré. Idéales pour le quotidien.',
                'prix': 45000,
                'stock': 30,
                'categorie': 'Vêtements',
                'image_url': 'https://picsum.photos/seed/sneakers/400/300'
            },
            
            # Maison & Décoration
            {
                'nom': 'Canapé 3 Places Moderne',
                'description': 'Canapé confortable avec revêtement en tissu premium. Structure en bois massif, coussins déhoussables.',
                'prix': 350000,
                'stock': 5,
                'categorie': 'Maison & Décoration',
                'image_url': 'https://picsum.photos/seed/canape/400/300'
            },
            {
                'nom': 'Lampe de Bureau LED',
                'description': 'Lampe LED avec variateur d\'intensité, bras articulé, port USB intégré. Design minimaliste.',
                'prix': 25000,
                'stock': 40,
                'categorie': 'Maison & Décoration',
                'image_url': 'https://picsum.photos/seed/lampe/400/300'
            },
            
            # Sports & Loisirs
            {
                'nom': 'Ballon de Football Officiel',
                'description': 'Ballon taille 5, coutures thermosoudées, surface texturée pour un meilleur contrôle.',
                'prix': 25000,
                'stock': 60,
                'categorie': 'Sports & Loisirs',
                'image_url': 'https://picsum.photos/seed/ballon/400/300'
            },
            {
                'nom': 'Tapis de Yoga Premium',
                'description': 'Tapis antidérapant 6mm, matière écologique, sangle de transport incluse. Dimensions: 183x61cm.',
                'prix': 18000,
                'stock': 35,
                'categorie': 'Sports & Loisirs',
                'image_url': 'https://picsum.photos/seed/yoga/400/300'
            },
        ]
        
        produits_crees = 0
        for prod_data in produits_data:
            # Récupérer la catégorie
            categorie = categories.get(prod_data['categorie'])
            
            # Vérifier si le produit existe déjà
            produit, created = Produit.objects.get_or_create(
                nom=prod_data['nom'],
                defaults={
                    'description': prod_data['description'],
                    'prix': prod_data['prix'],
                    'stock': prod_data['stock'],
                    'categorie': categorie,
                    'vendeur': vendeur,
                    'image_url': prod_data['image_url'],
                    'actif': True,
                }
            )
            
            if created:
                produits_crees += 1
                self.stdout.write(f"   ✅ Créé : {produit.nom} - {produit.prix} FCFA")
            else:
                self.stdout.write(f"   ⏭️  Existe déjà : {produit.nom}")
        
        # ---------------------------------------------------------------------
        # RÉSUMÉ
        # ---------------------------------------------------------------------
        
        self.stdout.write("\n" + "="*60)
        self.stdout.write(self.style.SUCCESS("  ✅ DONNÉES DE TEST CRÉÉES AVEC SUCCÈS !"))
        self.stdout.write("="*60)
        
        self.stdout.write(f"\n📊 RÉSUMÉ:")
        self.stdout.write(f"   - Catégories  : {Categorie.objects.count()}")
        self.stdout.write(f"   - Utilisateurs: {Utilisateur.objects.count()}")
        self.stdout.write(f"   - Produits    : {Produit.objects.count()}")
        
        self.stdout.write(f"\n🔗 TESTEZ L'API:")
        self.stdout.write(f"   - http://localhost:8000/api/produits/")
        self.stdout.write(f"   - http://localhost:8000/api/categories/")
        self.stdout.write(f"   - http://localhost:8000/api/produits/stats/")
        self.stdout.write(f"   - http://localhost:8000/admin/")
        
        self.stdout.write("\n")
