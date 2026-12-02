pipeline {
    agent any

    environment {
        Telegram_Token  = credentials('Telegram_Token')
        Telegram_ChatID = credentials('Telegram_ChatID')
        GITHUB_URL      = 'https://github.com/Tenghuyly2330/customer-api.git'
        DH_USERNAME     = 'tenghuy'
        DH_PASSWORD     = credentials('docker_hub_password')
        PROJECT_NAME    = 'customer_api'
    }

    parameters {
        choice(
            name: 'app_env',
            choices: ['dev', 'uat', 'prod'],
            description: 'Application ENV'
        )
    }

    stages {
        stage('Checkout') {
            steps {
                git branch: 'main', url: "${GITHUB_URL}"
                script {
                    env.APP_ENV = params.app_env ?: 'dev'
                    env.IMAGE_NAME = "${env.DH_USERNAME}/${env.PROJECT_NAME}:${env.APP_ENV}-v1.${env.BUILD_NUMBER}"
                }
            }
        }

        stage('Build') {
            steps {
                sh '''
                    python3 -m venv .venv
                    . .venv/bin/activate
                    pip install --no-cache-dir -r requirements.txt
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                    . .venv/bin/activate
                    python -m pytest -v
                '''
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t "$IMAGE_NAME" .'
            }
        }

        stage('Push Docker Image') {
            steps {
                sh '''
                    docker login -u "$DH_USERNAME" -p "$DH_PASSWORD"
                    docker push "$IMAGE_NAME"
                '''
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    CONTAINER_NAME="${PROJECT_NAME}_${APP_ENV}"
                    docker rm -f "$CONTAINER_NAME" || true
                    docker run -d --name "$CONTAINER_NAME" \
                        -p 9000:8000 \
                        --restart unless-stopped \
                        "$IMAGE_NAME"
                '''
            }
        }
    }

    post {
        always{
            script{
					sh """
						curl -s -X POST https://api.telegram.org/bot$Telegram_Token/sendMessage \
											-d chat_id=${Telegram_ChatID} \
											-d parse_mode="HTML" \
											-d disable_web_page_preview=true \
											-d text="<b>Stage</b>: Deploy ${PROJECT_NAME} \
											%0A<b>Status</b>: ${currentBuild.currentResult} \
											%0A<b>Version</b>: ${app_env}--v1.${BUILD_NUMBER} \
											%0A<b>Environment</b>: ${app_env} \
                                            %0A<b>Release Note</b>: ${Release_Note}
					"""
			}
        }
    }
}
