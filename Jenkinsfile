pipeline {
    agent any

    options {
        buildDiscarder(logRotator(numToKeepStr: '10'))
    }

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
                    def scmInfo = checkout scm
       
                    if (!env.BRANCH_NAME && scmInfo.GIT_BRANCH) {
                        env.BRANCH_NAME = scmInfo.GIT_BRANCH.contains('/') ? scmInfo.GIT_BRANCH.split('/')[-1] : scmInfo.GIT_BRANCH
                    }
                    
                    echo "확인된 브랜치: ${env.BRANCH_NAME}"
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
            when { expression { env.BRANCH_NAME?.equalsIgnoreCase('kanghaelee') } }
            steps {
                executeTest("tests/test_network", "test_results_kanghaelee.xml")
            }
        }

        stage('Test: SONWOOJIN (Network File)') {
            when { expression { env.BRANCH_NAME?.equalsIgnoreCase('SONWOOJIN') } }
            steps {
                executeTest("tests/test_network/test.network.py", "test_results_SONWOOJIN.xml")
            }
        }

        stage('Test: LeeHongJoo (Block Storage)') {
            when { expression { env.BRANCH_NAME?.equalsIgnoreCase('LeeHongJoo') } }
            steps {
                executeTest("tests/test_block_storage", "test_results_LeeHongJoo.xml")
            }
        }

        stage('Test: kimyejin (Compute)') {
            when { expression { env.BRANCH_NAME?.equalsIgnoreCase('kimyejin') } }
            steps {
                executeTest("tests/test_compute", "test_results_kimyejin.xml")
            }
        }

        stage('Test: kimyoojin (Network)') {
            when { expression { env.BRANCH_NAME?.equalsIgnoreCase('kimyoojin') } }
            steps {
                executeTest("tests/test_network", "test_results_kimyoojin.xml")
            }
        }

        stage('Test: Full Regression (Main)') {
            when { expression { env.BRANCH_NAME?.equalsIgnoreCase('main') } }
            steps {
                executeTest("tests", "test_results_main.xml")
            }
        }
    }

    post {
        always {
            junit allowEmptyResults: true, testResults: 'test_results_*.xml'
            step([$class: 'AllureReportPublisher', results: [[path: 'allure-results']]])
        }
        success {
            echo "✅ ${env.BRANCH_NAME} 브랜치 테스트 완료!"
        }
        failure {
            echo "❌ 테스트 실패! Allure Report를 확인하세요."
        }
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