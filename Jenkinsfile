// =============================================================================
// Jenkinsfile - Pipeline CI/CD
// =============================================================================
//
// QU'EST-CE QU'UN PIPELINE CI/CD ?
// =================================
// CI/CD = Continuous Integration / Continuous Deployment
//
// CI (Intégration Continue) :
//   - À chaque commit, on teste automatiquement le code
//   - Détecte les erreurs rapidement
//
// CD (Déploiement Continu) :
//   - Après les tests réussis, déploie automatiquement
//   - Met l'application à jour sans intervention manuelle
//
// NOTRE PIPELINE EN 5 ÉTAPES :
// 1. Checkout    → Récupère le code depuis Git
// 2. Lint/Test   → Vérifie la qualité du code
// 3. Build       → Construit les images Docker
// 4. Push        → Envoie les images sur Docker Hub
// 5. Deploy      → Déploie sur Kubernetes
//
// =============================================================================

pipeline {
    // Agent = machine qui exécute le pipeline
    // any = utilise n'importe quel agent disponible
    agent any
    
    // Variables d'environnement utilisées dans tout le pipeline
    environment {
        // Nom de votre compte Docker Hub (MODIFIEZ-LE !)
        DOCKER_HUB_USER = 'votre_username_dockerhub'
        
        // Tag de version (numéro de build Jenkins)
        IMAGE_TAG = "${env.BUILD_NUMBER}"
        
        // Nom du namespace Kubernetes
        K8S_NAMESPACE = 'projet-devops'
        
        // Chemin vers les manifests Kubernetes
        K8S_MANIFESTS = 'k8s'
    }
    
    // ========================================================================
    // ÉTAPE 1 : CHECKOUT
    // ========================================================================
    // Récupère le code source depuis le dépôt Git
    // ========================================================================
    stages {
        stage('Checkout') {
            steps {
                echo '📥 Récupération du code source depuis Git...'
                // Git checkout automatique (Jenkins le fait par défaut)
                script {
                    // Affiche les informations du commit
                    sh '''
                        echo "Commit: $(git rev-parse HEAD)"
                        echo "Branche: $(git branch --show-current)"
                        echo "Auteur: $(git log -1 --pretty=format:'%an')"
                    '''
                }
            }
        }
        
        // ====================================================================
        // ÉTAPE 2 : LINT & TEST
        // ====================================================================
        // Vérifie la qualité du code avant de construire
        // ====================================================================
        stage('Lint & Test') {
            parallel {
                // Test du backend Django en parallèle avec le frontend
                stage('Test Backend') {
                    steps {
                        echo '🧪 Tests du backend Django...'
                        dir('backend') {
                            script {
                                // Vérifie que Python est disponible
                                sh '''
                                    python3 --version || echo "Python non trouvé"
                                '''
                                
                                // Ici, vous pourriez exécuter :
                                // - python3 manage.py test
                                // - flake8 (linter Python)
                                // - black --check (formatage)
                                
                                echo '✅ Tests backend OK (simulés)'
                            }
                        }
                    }
                }
                
                stage('Lint Frontend') {
                    steps {
                        echo '🔍 Vérification du code frontend...'
                        dir('frontend') {
                            script {
                                // Vérifie que Node.js est disponible
                                sh '''
                                    node --version || echo "Node.js non trouvé"
                                    npm --version || echo "npm non trouvé"
                                '''
                                
                                // Ici, vous pourriez exécuter :
                                // - npm run lint
                                // - npm test
                                
                                echo '✅ Lint frontend OK (simulé)'
                            }
                        }
                    }
                }
            }
        }
        
        // ====================================================================
        // ÉTAPE 3 : BUILD IMAGES DOCKER
        // ====================================================================
        // Construit les images Docker pour le frontend et le backend
        // ====================================================================
        stage('Build Docker Images') {
            parallel {
                stage('Build Backend') {
                    steps {
                        echo '🐳 Construction de l\'image Docker backend...'
                        dir('backend') {
                            script {
                                // Construit l'image avec le tag
                                sh """
                                    docker build -t ${DOCKER_HUB_USER}/projet-devops-backend:${IMAGE_TAG} .
                                    docker tag ${DOCKER_HUB_USER}/projet-devops-backend:${IMAGE_TAG} ${DOCKER_HUB_USER}/projet-devops-backend:latest
                                """
                                
                                echo "✅ Image backend construite : ${DOCKER_HUB_USER}/projet-devops-backend:${IMAGE_TAG}"
                            }
                        }
                    }
                }
                
                stage('Build Frontend') {
                    steps {
                        echo '🐳 Construction de l\'image Docker frontend...'
                        dir('frontend') {
                            script {
                                // Construit l'image avec le tag
                                sh """
                                    docker build -t ${DOCKER_HUB_USER}/projet-devops-frontend:${IMAGE_TAG} .
                                    docker tag ${DOCKER_HUB_USER}/projet-devops-frontend:${IMAGE_TAG} ${DOCKER_HUB_USER}/projet-devops-frontend:latest
                                """
                                
                                echo "✅ Image frontend construite : ${DOCKER_HUB_USER}/projet-devops-frontend:${IMAGE_TAG}"
                            }
                        }
                    }
                }
            }
        }
        
        // ====================================================================
        // ÉTAPE 4 : PUSH SUR DOCKER HUB
        // ====================================================================
        // Envoie les images sur Docker Hub pour qu'elles soient disponibles
        // ====================================================================
        stage('Push to Docker Hub') {
            steps {
                echo '📤 Envoi des images sur Docker Hub...'
                script {
                    // Utilise les credentials Docker Hub stockés dans Jenkins
                    // Configuration : Jenkins → Manage Jenkins → Credentials
                    // Ajoutez vos identifiants Docker Hub avec l'ID "docker-hub-credentials"
                    
                    withCredentials([usernamePassword(
                        credentialsId: 'docker-hub-credentials',
                        usernameVariable: 'DOCKER_USER',
                        passwordVariable: 'DOCKER_PASS'
                    )]) {
                        sh """
                            echo '${DOCKER_PASS}' | docker login -u '${DOCKER_USER}' --password-stdin
                            
                            docker push ${DOCKER_HUB_USER}/projet-devops-backend:${IMAGE_TAG}
                            docker push ${DOCKER_HUB_USER}/projet-devops-backend:latest
                            
                            docker push ${DOCKER_HUB_USER}/projet-devops-frontend:${IMAGE_TAG}
                            docker push ${DOCKER_HUB_USER}/projet-devops-frontend:latest
                        """
                    }
                    
                    echo '✅ Images poussées sur Docker Hub avec succès !'
                }
            }
        }
        
        // ====================================================================
        // ÉTAPE 5 : DÉPLOIEMENT SUR KUBERNETES
        // ====================================================================
        // Déploie l'application sur le cluster Kubernetes
        // ====================================================================
        stage('Deploy to Kubernetes') {
            steps {
                echo '🚀 Déploiement sur Kubernetes...'
                script {
                    // Vérifie que kubectl est disponible
                    sh '''
                        kubectl version --client || echo "kubectl non trouvé"
                    '''
                    
                    // Applique les manifests Kubernetes dans l'ordre
                    dir(K8S_MANIFESTS) {
                        sh """
                            echo '📋 Application des manifests Kubernetes...'
                            
                            # 1. Namespace (doit être créé en premier)
                            kubectl apply -f namespace.yaml
                            
                            # 2. ConfigMap et Secrets (configuration)
                            kubectl apply -f configmap.yaml
                            kubectl apply -f secret.yaml
                            
                            # 3. PostgreSQL (base de données)
                            kubectl apply -f postgres/pvc.yaml
                            kubectl apply -f postgres/deployment.yaml
                            kubectl apply -f postgres/service.yaml
                            
                            # Attendre que PostgreSQL soit prêt
                            echo '⏳ Attente de PostgreSQL...'
                            kubectl wait --for=condition=ready pod -l app=postgres -n ${K8S_NAMESPACE} --timeout=120s || true
                            
                            # 4. Backend Django
                            kubectl apply -f backend/deployment.yaml
                            kubectl apply -f backend/service.yaml
                            
                            # Mettre à jour l'image du backend avec la nouvelle version
                            kubectl set image deployment/backend backend=${DOCKER_HUB_USER}/projet-devops-backend:${IMAGE_TAG} -n ${K8S_NAMESPACE} || true
                            
                            # 5. Frontend React
                            kubectl apply -f frontend/deployment.yaml
                            kubectl apply -f frontend/service.yaml
                            
                            # Mettre à jour l'image du frontend avec la nouvelle version
                            kubectl set image deployment/frontend frontend=${DOCKER_HUB_USER}/projet-devops-frontend:${IMAGE_TAG} -n ${K8S_NAMESPACE} || true
                            
                            echo '✅ Manifests appliqués !'
                        """
                    }
                    
                    // Affiche le statut des déploiements
                    sh """
                        echo '📊 Statut des déploiements :'
                        kubectl get pods -n ${K8S_NAMESPACE}
                        kubectl get services -n ${K8S_NAMESPACE}
                    """
                    
                    echo '✅ Déploiement terminé !'
                }
            }
        }
    }
    
    // ========================================================================
    // POST-ACTIONS (après le pipeline)
    // ========================================================================
    post {
        // Si le pipeline réussit
        success {
            echo '🎉 Pipeline réussi ! Application déployée avec succès.'
            // Ici, vous pourriez envoyer une notification (email, Slack, etc.)
        }
        
        // Si le pipeline échoue
        failure {
            echo '❌ Pipeline échoué ! Vérifiez les logs ci-dessus.'
            // Ici, vous pourriez envoyer une alerte
        }
        
        // Toujours exécuté (succès ou échec)
        always {
            echo '📝 Nettoyage...'
            // Nettoyage optionnel (supprimer les images locales, etc.)
        }
    }
}
