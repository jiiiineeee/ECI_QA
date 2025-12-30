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
                script {
                    def branchToCheckout = env.BRANCH_NAME ?: 'SONWOOJIN' 
                    git url: 'https://kdt-gitlab.elice.io/qa_track/class_02/qa-project2/team_1/team1_eci_project.git', 
                        branch: branchToCheckout,
                        credentialsId: 'gooreumi' 
                }
            }
        }

        stage('Prepare Environment') {
            steps {
                script {
                    withCredentials([file(credentialsId: 'team1_env', variable: 'ENV_FILE')]) {
                        sh "cp \$ENV_FILE .env"
                    }
                    sh "${VENV_PATH}/bin/pip install -r requirements.txt"
                }
            }
        }


        stage('Test: kanghaelee (Network)') {
            when { branch 'kanghaelee' }
            steps {
                executeTest("tests/test_network", "test_results_kanghaelee.xml")
            }
        }

        stage('Test: SONWOOJIN (Network File)') {
            when { branch 'SONWOOJIN' }
            steps {
                executeTest("tests/test_network/test.network.py", "test_results_SONWOOJIN.xml")
            }
        }

        stage('Test: LeeHongJoo (Block Storage)') {
            when { branch 'LeeHongJoo' }
            steps {
                executeTest("tests/test_block_storage", "test_results_LeeHongJoo.xml")
            }
        }

        stage('Test: kimyejin (Compute)') {
            when { branch 'kimyejin' }
            steps {
                executeTest("tests/test_compute", "test_results_kimyejin.xml")
            }
        }

        stage('Test: kimyoojin (Network)') {
            when { branch 'kimyoojin' }
            steps {
                executeTest("tests/test_network", "test_results_kimyoojin.xml")
            }
        }

        stage('Test: Full Regression (Main)') {
            when { branch 'main' }
            steps {
                executeTest("tests", "test_results_main.xml")
            }
        }
    }

    post {
        always {
            junit 'test_results_*.xml'
            step([$class: 'AllureReportPublisher', results: [[path: 'allure-results']]])
        }
        success { echo "✅ 테스트 성공" }
        failure { echo "❌ 테스트 실패" }
    }
}

def executeTest(testPath, reportName) {
    withEnv(['CI_MODE=true', "PYTHONPATH=${WORKSPACE}"]) {
        sh """
        xvfb-run --auto-servernum --server-args="${VIRTUAL_DISPLAY_ARGS}" \
        ${VENV_PATH}/bin/python -m pytest ${testPath} \
        -v --maxfail=30 --disable-warnings \
        --junitxml=${reportName} \
        --alluredir=allure-results
        """
    }
}