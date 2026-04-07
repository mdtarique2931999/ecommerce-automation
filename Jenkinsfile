pipeline {
    agent any

    stages {
        stage('Clone Repository') {
            steps {
                git 'https://github.com/mdtarique2931999/ecommerce-automation.git'
            }
        }
        stage('Install Dependencies') {
            steps {
                sh 'pip install -r requirements.txt'
            }
        }
        stage('Run Tests') {
            steps {
                sh 'pytest tests/ --html=reports/report.html --self-contained-html -v'
            }
        }
    }

    post {
        always {
            archiveArtifacts artifacts: 'reports/report.html', allowEmptyArchive: true
        }
    }
}
