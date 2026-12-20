pipeline {
    agent {
        label 'fa23-bse-039-linux'
    }

    environment {
        REPORT_RECEIVER_URL = 'http://host.docker.internal:5001/report'
    }

    stages {
        stage('Checkout') {
            steps {
                echo 'Stage 1: Checking out source code from GitHub...'
                checkout scm
                sh 'git log -1 --oneline'
            }
        }

        stage('Environment Check') {
            steps {
                echo 'Stage 2: Verifying Jenkins Execution Environment...'
                echo "Job Name     : ${env.JOB_NAME}"
                echo "Build Number : ${env.BUILD_NUMBER}"
                echo "Agent Name   : ${env.NODE_NAME}"
                echo "Workspace    : ${env.WORKSPACE}"
                sh '''
                    hostname
                    node --version
                    npm --version
                    python3 --version
                '''
            }
        }

        stage('Install Dependencies') {
            steps {
                echo 'Stage 3: Installing Python and Node.js dependencies...'
                sh '''
                    python3 -m venv .venv
                    .venv/bin/pip install --upgrade pip
                    .venv/bin/pip install -r requirements.txt
                    npm ci
                '''
            }
        }

        stage('Test') {
            steps {
                echo 'Stage 4: Executing automated Jest test suite...'
                catchError(buildResult: 'FAILURE', stageResult: 'FAILURE') {
                    sh '''
                        mkdir -p artifacts
                        npm test -- --json --outputFile=artifacts/jest-results.json
                    '''
                }
            }
        }

        stage('Generate Report') {
            steps {
                echo 'Stage 5: Generating structured JSON test report...'
                sh '.venv/bin/python scripts/generate_jenkins_report.py'
                sh 'cat artifacts/test-report.json'
            }
        }

        stage('Archive Artifacts') {
            steps {
                echo 'Stage 6: Archiving test reports and build evidence in Jenkins...'
                archiveArtifacts artifacts: 'artifacts/*.json', fingerprint: true, allowEmptyArchive: false
            }
        }

        stage('Send Report') {
            steps {
                echo 'Stage 7: Sending JSON test report to local Flask report receiver...'
                sh '.venv/bin/python scripts/send_jenkins_report.py'
            }
        }
    }

    post {
        always {
            echo "Pipeline completed on agent ${env.NODE_NAME} with status: ${currentBuild.currentResult}"
        }
    }
}
