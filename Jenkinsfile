pipeline {
    agent any

    environment {
        VENV_PATH = '/opt/venv'
        VIRTUAL_DISPLAY_ARGS = '-screen 0 1920x1080x24'
    }

    stages {
        stage('Clean Workspace') {
            steps {
                cleanWs() 
            }
        }

        stage('Checkout') {
            steps {
                echo '코드 가져오는 중...'
                script {
                    def branchToCheckout = env.BRANCH_NAME ?: 'main' 
                    
                    git url: 'https://kdt-gitlab.elice.io/qa_track/class_02/qa-project2/team_1/team1_eci_project.git', 
                        branch: branchToCheckout,
                        credentialsId: 'gooreumi' 
                }
            }
        }

        stage('Setup & Test') {
            steps {
                script {
                    withCredentials([file(credentialsId: 'team1_env', variable: 'ENV_FILE')]) {
                        sh "cp \$ENV_FILE .env"
                        echo ".env 파일 생성 완료!"
                    }
                    echo "필수 패키지 설치 중 (requirements.txt)..."
                    sh "${VENV_PATH}/bin/pip install -r requirements.txt"
                    // 브랜치별로 실행할 테스트 경로 설정
                    def testPath = ""
                    def reportName = "test_results_${env.BRANCH_NAME ?: 'default'}.xml"

                    switch(env.BRANCH_NAME) {
                        case 'kanghaelee': testPath = "tests/test_network"; break
                        case 'SONWOOJIN':  testPath = "tests/test_network/test.network.py"; break
                        case 'LeeHongJoo': testPath = "tests/test_block_storage"; break
                        case 'kimyejin':   testPath = "tests/test_compute"; break
                        case 'kimyoojin':  testPath = "tests/test_network"; break
                        case 'main':       testPath = "tests"; break
                        default:           testPath = "tests"; break
                    }

                    echo "실행 브랜치: ${env.BRANCH_NAME} -> 테스트 경로: ${testPath}"

                    withEnv(['CI_MODE=true']) {
                        sh """
                        xvfb-run --auto-servernum --server-args="${VIRTUAL_DISPLAY_ARGS}" \
                        python -m pytest ${testPath} \
                        -v --maxfail=30 --disable-warnings \
                        --junitxml=${reportName} \
                        --alluredir=allure-results
                        """
                    }
                }
            }
            post {
                always {
                    junit 'test_results_*.xml'

                    step([$class: 'AllureReportPublisher', results: [[path: 'allure-results']]])
                }
            }
        }
    }

    post {
        success {
            echo "✅ 모든 테스트 과정이 성공적으로 완료되었습니다."
        }
        failure {
            echo "❌ 테스트 중 오류가 발생했습니다."
        }
    }
}