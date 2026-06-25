pipeline {
    agent any

    stages {

        stage('Clone') {
            steps {
                git 'https://github.com/245123751023-tech/my-python-app.git'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t my-python-app .'
            }
        }

        stage('Run Container') {
            steps {
                sh '''
                docker rm -f my-python-container || true
                docker run --name my-python-container my-python-app
                '''
            }
        }
    }
}
