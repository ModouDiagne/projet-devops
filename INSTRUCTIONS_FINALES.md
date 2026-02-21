# Instructions Finales - Préparation des Livrables

Votre dépôt GitHub est configuré : **https://github.com/ModouDiagne/projet-devops**

---

## ✅ Étape 1 : Pousser le Code sur GitHub

Le commit est prêt. Il ne reste plus qu'à pousser :

```bash
cd projet-devops

# Option A : Utiliser le script
./PUSH_TO_GITHUB.sh

# Option B : Commandes manuelles
git branch -M main
git push -u origin main
```

**Si vous êtes demandé vos identifiants GitHub** :
- Username : Votre nom d'utilisateur GitHub
- Password : Utilisez un **Personal Access Token** (pas votre mot de passe)
  - Créer un token : https://github.com/settings/tokens
  - Scopes nécessaires : `repo`

---

## ✅ Étape 2 : Créer l'Archive ZIP

```bash
cd projet-devops
./create_archive.sh
```

L'archive sera créée : `projet-devops-modou-diagne-YYYYMMDD.zip`

---

## ✅ Étape 3 : Prendre les Screenshots

Consultez **GUIDE_SCREENSHOTS.md** pour la liste complète.

**Screenshots essentiels** :
1. `docker compose ps` (conteneurs Docker)
2. Application frontend (http://localhost:3080)
3. `kubectl get pods -n projet-devops`
4. Interface Jenkins
5. Pipeline réussi

Créez un dossier `screenshots/` et placez-y toutes les images.

---

## ✅ Étape 4 : Générer le PDF

### Option A : Avec Pandoc

```bash
# Installer Pandoc
sudo apt install pandoc texlive-latex-base texlive-fonts-recommended

# Générer le PDF
cd projet-devops
pandoc DOCUMENT_SYNTHESE.md -o DOCUMENT_SYNTHESE.pdf --pdf-engine=pdflatex
```

### Option B : Avec LibreOffice (plus simple)

1. Ouvrir `DOCUMENT_SYNTHESE.md` avec LibreOffice Writer
2. **Insérer les screenshots** aux emplacements indiqués dans le document
3. Fichier → Exporter au format PDF
4. Vérifier que le PDF fait **maximum 10 pages**

---

## 📋 Checklist Finale

Avant de remettre, vérifiez :

- [ ] **Code poussé sur GitHub** : https://github.com/ModouDiagne/projet-devops
- [ ] **Archive ZIP créée** : `projet-devops-modou-diagne-*.zip`
- [ ] **PDF généré** : `DOCUMENT_SYNTHESE.pdf` avec screenshots
- [ ] **PDF fait max 10 pages**

---

## 📝 Format de Remise

Créez un fichier `REMISE.txt` :

```
PROJET DEVOPS - MODOU DIAGNE
============================

1. Lien vers le dépôt Git :
   https://github.com/ModouDiagne/projet-devops

2. Archive ZIP :
   projet-devops-modou-diagne-YYYYMMDD.zip

3. Document PDF de synthèse :
   DOCUMENT_SYNTHESE.pdf
```

---

## 🆘 Aide

**Problème avec Git Push** :
- Vérifiez que vous avez un Personal Access Token GitHub
- Voir : https://github.com/settings/tokens

**Problème avec Pandoc** :
- Utilisez LibreOffice si Pandoc ne fonctionne pas
- C'est plus simple et donne de bons résultats

**Problème avec les Screenshots** :
- Consultez GUIDE_SCREENSHOTS.md pour les instructions détaillées
- Utilisez `flameshot` ou `gnome-screenshot` sur Linux

---

**Bon courage pour la remise finale !** 🚀
