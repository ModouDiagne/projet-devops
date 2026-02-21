# Commandes Git - À Exécuter Manuellement

Votre dépôt GitHub est configuré : **https://github.com/ModouDiagne/projet-devops**

Les fichiers sont déjà ajoutés à Git. Il ne reste plus qu'à faire le commit et pousser.

---

## 📝 Étape 1 : Créer le Commit

Exécutez ces commandes dans votre terminal :

```bash
cd "/home/modou/MODOU_DIAGNE/COURS MD/systeme repartie/projet_examen/projet-devops"

# Vérifier que les fichiers sont bien ajoutés
git status

# Créer le commit (copiez-collez cette commande complète)
git commit -m "Projet DevOps complet - Modou Diagne" -m "- Frontend React avec Nginx" -m "- Backend Django REST Framework" -m "- Base de données PostgreSQL" -m "- Docker Compose pour développement local" -m "- Manifests Kubernetes (Minikube)" -m "- Playbooks Ansible (Docker, Kubernetes, Jenkins)" -m "- Pipeline CI/CD Jenkins complet" -m "- Documentation complète"
```

**OU** utilisez cette version plus simple :

```bash
git commit -m "Projet DevOps complet - Modou Diagne"
```

---

## 🚀 Étape 2 : Pousser sur GitHub

```bash
# Renommer la branche en main (si nécessaire)
git branch -M main

# Pousser le code
git push -u origin main
```

**Si vous êtes demandé vos identifiants** :
- **Username** : `ModouDiagne`
- **Password** : Utilisez un **Personal Access Token** (pas votre mot de passe)
  - Créer un token : https://github.com/settings/tokens
  - Cliquez sur "Generate new token (classic)"
  - Scopes : Cochez `repo`
  - Copiez le token et utilisez-le comme mot de passe

---

## ✅ Vérification

Après le push, vérifiez que tout est bien sur GitHub :

1. Allez sur : https://github.com/ModouDiagne/projet-devops
2. Vous devriez voir tous vos fichiers

---

## 📦 Prochaines Étapes

Une fois le code poussé :

1. **Créer l'archive ZIP** :
   ```bash
   ./create_archive.sh
   ```

2. **Prendre les screenshots** :
   - Consultez `GUIDE_SCREENSHOTS.md`

3. **Générer le PDF** :
   - Consultez `INSTRUCTIONS_FINALES.md`

---

**Bon courage !** 🚀
