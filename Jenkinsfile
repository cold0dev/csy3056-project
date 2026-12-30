pipeline {
    agent any
    options { skipDefaultCheckout(true) }
    stages {
        stage('Checkout') {
            steps { checkout scm }
        }
        stage('Setup') {
            steps { bat 'python --version' }
        }
        stage('Validate Application') {
            steps {
                bat 'python -m pip install --no-cache-dir -r requirements.txt'
                bat 'python -m compileall -q src tests'
                bat 'python -m pytest -v'
            }
        }
        stage('Package Release') {
            steps { bat 'python scripts/build_release.py' }
        }
        stage('Archive Release') {
            steps { archiveArtifacts artifacts: 'dist/*.pyz', fingerprint: true }
        }
        stage('Build Metadata') {
            steps {
                bat 'echo Build Number: %BUILD_NUMBER% > build-info.txt'
                archiveArtifacts artifacts: 'build-info.txt', fingerprint: true
            }
        }
    }
}
