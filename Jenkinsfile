pipeline {
    agent any

    stages {
        // ---------- CI (Continuous Integration) ----------
        stage('Checkout') {
            steps {
                checkout scm
            }
        }
        stage('Install') {
            steps {
                sh 'pip install -r requirements.txt'
            }
        }
        stage('Test') {
            steps {
                sh 'python -m pytest'
            }
        }
        stage('Run Pipeline') {
            steps {
                sh 'python game_pipeline.py'
            }
        }

        // ---------- CD (Continuous Delivery) ----------
        stage('Deploy') {
            steps {
                // Package the tested code into a release file
                sh 'mkdir -p deploy && cp game_pipeline.py deploy/'
                sh 'tar -czf game-pipeline-release.tar.gz deploy'
                // Save the release in Jenkins so it can be downloaded
                archiveArtifacts artifacts: 'game-pipeline-release.tar.gz', fingerprint: true
            }
        }
    }

    post {
        success { echo 'CI/CD finished successfully - release is ready!' }
        failure { echo 'Pipeline failed - check the logs.' }
    }
}
