# Guide des Livrables - Projet DevOps

Ce guide vous explique comment préparer les 3 livrables demandés pour la remise du projet.

---

## 📋 Livrables à Remettre

Selon le cahier des charges, vous devez remettre :

1. **Lien vers le dépôt Git du projet**
2. **Archive ZIP complète du projet**
3. **Document PDF de synthèse** (10 pages max)

---

## 1. Dépôt Git

### 1.1 Créer un compte GitHub/GitLab

Si vous n'avez pas encore de compte :
- **GitHub** : https://github.com/signup
- **GitLab** : https://gitlab.com/users/sign_in

### 1.2 Initialiser le dépôt Git

```bash
cd projet-devops

# Initialiser Git (si pas déjà fait)
git init

# Ajouter tous les fichiers (sauf ceux dans .gitignore)
git add .

# Premier commit
git commit -m "Initial commit - Projet DevOps complet"

# Créer un dépôt sur GitHub/GitLab (via l'interface web)
# Puis ajouter le remote et pousser :

git remote add origin https://github.com/VOTRE_USERNAME/projet-devops.git
git branch -M main
git push -u origin main
```

### 1.3 Structure du dépôt

Votre dépôt doit contenir :
```
projet-devops/
├── README.md                    ✅ Documentation principale
├── GUIDE_UTILISATION.md         ✅ Guide d'utilisation
├── CONCEPTION.md                ✅ Architecture et choix techniques
├── DOCUMENT_SYNTHESE.md         ✅ Template du document PDF
├── ETAT_PROJET.md               ✅ Checklist du projet
├── .gitignore                   ✅ Exclusion des fichiers sensibles
├── .env.example                 ✅ Modèle de configuration
├── docker-compose.yml           ✅ Configuration Docker Compose
├── Jenkinsfile                  ✅ Pipeline CI/CD
├── deploy.sh                    ✅ Script de déploiement
├── create_archive.sh            ✅ Script pour créer l'archive
│
├── frontend/                    ✅ Application React
│   ├── Dockerfile
│   ├── nginx.conf
│   ├── package.json
│   └── src/
│
├── backend/                     ✅ API Django
│   ├── Dockerfile
│   ├── requirements.txt
│   └── config/
│
├── k8s/                         ✅ Manifests Kubernetes
│   ├── namespace.yaml
│   ├── configmap.yaml
│   ├── secret.yaml
│   ├── postgres/
│   ├── backend/
│   └── frontend/
│
└── ansible/                     ✅ Automatisation
    ├── inventory.ini
    ├── ansible.cfg
    ├── playbook.yml
    └── roles/
```

### 1.4 Lien à fournir

Format du lien :
- **GitHub** : `https://github.com/VOTRE_USERNAME/projet-devops`
- **GitLab** : `https://gitlab.com/VOTRE_USERNAME/projet-devops`

---

## 2. Archive ZIP

### 2.1 Créer l'archive automatiquement

```bash
cd projet-devops
./create_archive.sh
```

Le script crée une archive nommée : `projet-devops-modou-diagne-YYYYMMDD.zip`

### 2.2 Créer l'archive manuellement

Si vous préférez créer l'archive manuellement :

```bash
cd projet-devops

# Créer l'archive en excluant les fichiers inutiles
zip -r projet-devops-modou-diagne.zip . \
    -x "node_modules/*" \
    -x "__pycache__/*" \
    -x "*.pyc" \
    -x ".env" \
    -x "*.log" \
    -x ".git/*" \
    -x "dist/*" \
    -x "build/*" \
    -x ".venv/*" \
    -x "venv/*" \
    -x "*.swp" \
    -x "*.swo" \
    -x ".DS_Store" \
    -x "Thumbs.db"
```

### 2.3 Vérifier le contenu de l'archive

```bash
# Lister le contenu
unzip -l projet-devops-modou-diagne.zip

# Vérifier la taille (ne doit pas être trop grosse)
ls -lh projet-devops-modou-diagne.zip
```

### 2.4 Contenu de l'archive

L'archive doit contenir **TOUS** les fichiers du projet SAUF :
- ❌ `node_modules/` (trop volumineux, peut être réinstallé)
- ❌ `__pycache__/` (fichiers temporaires Python)
- ❌ `.env` (fichiers sensibles, utilisez `.env.example`)
- ❌ `.git/` (historique Git, pas nécessaire dans l'archive)
- ❌ Fichiers temporaires (`.swp`, `.swo`, etc.)

---

## 3. Document PDF de Synthèse

### 3.1 Préparer le document

Le template est disponible dans `DOCUMENT_SYNTHESE.md`.

### 3.2 Ajouter les screenshots

Vous devez ajouter des captures d'écran pour :

1. **Docker Compose** :
   - `docker compose ps` montrant les conteneurs en cours d'exécution
   - Interface web de l'application (http://localhost:3080)

2. **Kubernetes** :
   - `kubectl get pods -n projet-devops`
   - `kubectl get services -n projet-devops`
   - Logs d'un pod (`kubectl logs ...`)

3. **Jenkins** :
   - Interface Jenkins (http://localhost:8080)
   - Pipeline en cours d'exécution
   - Pipeline réussi (vert)

4. **Application** :
   - Page d'accueil du frontend
   - Réponse de l'API (via curl ou Postman)

### 3.3 Générer le PDF

#### Option 1 : Avec Pandoc (recommandé)

```bash
# Installer Pandoc et LaTeX
sudo apt install pandoc texlive-latex-base texlive-fonts-recommended

# Générer le PDF
pandoc DOCUMENT_SYNTHESE.md -o DOCUMENT_SYNTHESE.pdf --pdf-engine=pdflatex
```

#### Option 2 : Avec Markdown to PDF (extension VS Code)

1. Installer l'extension "Markdown PDF" dans VS Code
2. Ouvrir `DOCUMENT_SYNTHESE.md`
3. Clic droit → "Markdown PDF: Export (pdf)"

#### Option 3 : Avec LibreOffice

1. Ouvrir `DOCUMENT_SYNTHESE.md` avec LibreOffice Writer
2. Insérer les screenshots aux emplacements indiqués
3. Exporter en PDF : Fichier → Exporter au format PDF

### 3.4 Vérifier le PDF

- ✅ Maximum 10 pages
- ✅ Toutes les sections présentes
- ✅ Screenshots ajoutés
- ✅ Format lisible et professionnel

### 3.5 Structure du PDF

1. **Page 1** : Page de garde (Titre, Auteur, Date)
2. **Page 2** : Table des matières
3. **Pages 3-4** : Introduction du projet
4. **Pages 5-6** : Architecture et technologies
5. **Pages 7-8** : Screenshots et logs de déploiement
6. **Pages 9-10** : Pipeline CI/CD et Conclusion

---

## ✅ Checklist de Remise

Avant de remettre votre projet, vérifiez :

### Dépôt Git
- [ ] Dépôt créé sur GitHub/GitLab
- [ ] Tous les fichiers commités et poussés
- [ ] README.md présent et complet
- [ ] Lien du dépôt noté quelque part

### Archive ZIP
- [ ] Archive créée avec `create_archive.sh` ou manuellement
- [ ] Taille raisonnable (< 50 MB si possible)
- [ ] Contenu vérifié avec `unzip -l`
- [ ] Fichiers sensibles exclus (.env, etc.)

### Document PDF
- [ ] Document généré depuis `DOCUMENT_SYNTHESE.md`
- [ ] Maximum 10 pages
- [ ] Screenshots ajoutés
- [ ] Toutes les sections présentes
- [ ] Format professionnel

### Code Source
- [ ] Application fonctionne avec Docker Compose
- [ ] Application fonctionne sur Kubernetes
- [ ] Pipeline Jenkins fonctionne
- [ ] Documentation complète

---

## 📝 Format de Remise

Généralement, vous devez remettre :

1. **Un document texte** contenant :
   - Lien vers le dépôt Git
   - Nom de l'archive ZIP
   - Nom du document PDF

2. **L'archive ZIP** (par email ou plateforme de remise)

3. **Le document PDF** (par email ou plateforme de remise)

**Exemple de document de remise** :

```
PROJET DEVOPS - MODOU DIAGNE
============================

1. Lien vers le dépôt Git :
   https://github.com/modou-diagne/projet-devops

2. Archive ZIP :
   projet-devops-modou-diagne-20260216.zip

3. Document PDF de synthèse :
   DOCUMENT_SYNTHESE.pdf
```

---

## 🆘 Aide

Si vous rencontrez des problèmes :

1. **Git** : Consultez https://git-scm.com/doc
2. **Archive** : Vérifiez que tous les fichiers sont présents
3. **PDF** : Utilisez LibreOffice si Pandoc ne fonctionne pas

---

**Bon courage pour la remise !** 🚀
