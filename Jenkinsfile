# CI/CD Pipeline Configuration for Jenkins
# This is an alternative CI/CD configuration using Jenkins

pipeline {
    agent any

    triggers {
        // Trigger on push to main branch
        githubPush()
    }

    stages {
        stage('Checkout') {
            steps {
                git branch: 'main', url: 'https://github.com/your-username/your-repo.git'
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    python -m pip install --upgrade pip
                    pip install -r requirements.txt
                '''
            }
        }

        stage('Run Tests') {
            steps {
                sh '''
                    pytest tests/ -v --cov=. --cov-report=xml
                '''
            }
        }

        stage('Build Docker Image') {
            steps {
                sh '''
                    docker build -t ci-cd-app:${BUILD_NUMBER} .
                    docker tag ci-cd-app:${BUILD_NUMBER} ci-cd-app:latest
                '''
            }
        }

        stage('Security Scan') {
            steps {
                sh '''
                    pip install bandit safety
                    bandit -r . -f json -o bandit-report.json || true
                    safety check --file requirements.txt || true
                '''
            }
        }

        stage('Deploy to Test Environment') {
            when {
                branch 'main'
            }
            steps {
                sh '''
                    docker run -d -p 5001:5000 --name test-app-${BUILD_NUMBER} ci-cd-app:${BUILD_NUMBER}
                    sleep 5
                    curl -f http://localhost:5001/ || exit 1
                    docker stop test-app-${BUILD_NUMBER}
                    docker rm test-app-${BUILD_NUMBER}
                '''
            }
        }

        stage('Deploy to Production') {
            when {
                branch 'main'
            }
            steps {
                sh '''
                    # Deploy to production environment
                    # Example: Push to Docker registry
                    docker tag ci-cd-app:${BUILD_NUMBER} your-registry/ci-cd-app:${BUILD_NUMBER}
                    docker push your-registry/ci-cd-app:${BUILD_NUMBER}
                '''
            }
        }
    }

    post {
        always {
            // Archive test results
            junit 'test-results.xml'
            
            // Archive coverage report
            publishHTML([
                reportDir: 'htmlcov',
                reportFiles: 'index.html',
                reportName: 'Coverage Report'
            ])
        }

        success {
            echo 'Pipeline succeeded!'
        }

        failure {
            echo 'Pipeline failed!'
        }
    }
}
