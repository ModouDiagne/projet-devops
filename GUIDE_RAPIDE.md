# Guide Rapide - Préparation des Livrables

Guide ultra-rapide pour préparer les 3 livrables en 10 minutes.

---

## 🚀 Étape 1 : Initialiser Git (2 minutes)

```bash
cd projet-devops

# Initialiser Git
git init

# Vérifier que .gitignore existe
ls -la .gitignore

# Ajouter tous les fichiers
git add .

# Premier commit
git commit -m "Projet DevOps complet - Modou Diagne"
```

**Créer le dépôt sur GitHub** :
1. Allez sur https://github.com
2. Cliquez sur "New Repository"
3. Nom : `projet-devops`
4. **Ne cochez PAS** "Initialize with README"
5. Cliquez sur "Create repository"
6. Copiez l'URL (ex: `https://github.com/VOTRE_USERNAME/projet-devops.git`)

**Pousser le code** :
```bash
# Remplacez VOTRE_USERNAME par votre nom d'utilisateur GitHub
git remote add origin https://github.com/VOTRE_USERNAME/projet-devops.git
git branch -M main
git push -u origin main
```

✅ **Lien du dépôt** : `https://github.com/VOTRE_USERNAME/projet-devops`

---

## 📦 Étape 2 : Créer l'Archive ZIP (1 minute)

```bash
cd projet-devops
./create_archive.sh
```

✅ **Archive créée** : `projet-devops-modou-diagne-YYYYMMDD.zip`

---

## 📄 Étape 3 : Générer le PDF (5 minutes)

### Option A : Avec Pandoc (recommandé)

```bash
# Installer Pandoc
sudo apt install pandoc texlive-latex-base texlive-fonts-recommended

# Générer le PDF
cd projet-devops
pandoc DOCUMENT_SYNTHESE.md -o DOCUMENT_SYNTHESE.pdf --pdf-engine=pdflatex
```

### Option B : Avec LibreOffice (plus simple)

1. Ouvrir `DOCUMENT_SYNTHESE.md` avec LibreOffice Writer
2. Insérer les screenshots aux emplacements indiqués
3. Fichier → Exporter au format PDF

### Option C : Avec VS Code (si vous avez l'extension)

1. Installer l'extension "Markdown PDF"
2. Ouvrir `DOCUMENT_SYNTHESE.md`
3. Clic droit → "Markdown PDF: Export (pdf)"

✅ **PDF créé** : `DOCUMENT_SYNTHESE.pdf`

---

## 📸 Étape 4 : Prendre les Screenshots (10-15 minutes)

**Consultez** : `GUIDE_SCREENSHOTS.md` pour la liste complète

**Screenshots essentiels (minimum)** :
1. ✅ `docker compose ps` (conteneurs Docker)
2. ✅ Application frontend (http://localhost:3080)
3. ✅ `kubectl get pods -n projet-devops` (pods Kubernetes)
4. ✅ Interface Jenkins avec pipeline
5. ✅ Pipeline réussi (vert)

**Où les prendre** :
- Créez un dossier `screenshots/`
- Nommez-les : `01-docker-compose.png`, `02-frontend.png`, etc.

**Comment les ajouter au PDF** :
1. Ouvrez `DOCUMENT_SYNTHESE.pdf` avec LibreOffice
2. Insérez les images aux emplacements indiqués dans le document
3. Réexportez en PDF

---

## ✅ Checklist Finale

Avant de remettre, vérifiez :

- [ ] **Dépôt Git** : Code poussé sur GitHub/GitLab
- [ ] **Archive ZIP** : Créée et vérifiée
- [ ] **PDF** : Généré avec screenshots, max 10 pages
- [ ] **Lien Git** : Noté quelque part

---

## 🎯 Format de Remise

Créez un fichier texte `REMISE.txt` :

```
PROJET DEVOPS - MODOU DIAGNE
============================

1. Lien vers le dépôt Git :
   https://github.com/VOTRE_USERNAME/projet-devops

2. Archive ZIP :
   projet-devops-modou-diagne-YYYYMMDD.zip

3. Document PDF de synthèse :
   DOCUMENT_SYNTHESE.pdf
```

---

## 🆘 Aide Rapide

**Problème Git** :
```bash
# Vérifier l'état
git status

# Voir les remotes
git remote -v
```

**Problème Archive** :
```bash
# Vérifier le contenu
unzip -l projet-devops-modou-diagne-*.zip | head -20
```

**Problème PDF** :
- Utilisez LibreOffice si Pandoc ne fonctionne pas
- Vérifiez que les screenshots sont bien insérés

---

**Temps total estimé** : 20-30 minutes

**Bon courage !** 🚀
