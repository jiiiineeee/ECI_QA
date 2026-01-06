pipeline {
    agent any

    options {
        buildDiscarder(logRotator(numToKeepStr: '10'))
        disableConcurrentBuilds()
    }

    environment {
        CI_MODE = 'true'
        CI = 'true'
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
                    env.BRANCH_NAME = env.BRANCH_NAME ?: (scmInfo.GIT_BRANCH.contains('/') ? scmInfo.GIT_BRANCH.split('/')[-1] : scmInfo.GIT_BRANCH)
                    echo "Current Branch: ${env.BRANCH_NAME}"
                }
            }
        }

        stage('Prepare Environment') {
            steps {
                script {
                    sh "sudo chmod 666 /var/run/docker.sock || true"
                    
                    sh "rm -rf reports && mkdir -p reports && chmod 777 reports"
                    
                    withCredentials([file(credentialsId: 'team1_env', variable: 'ENV_FILE')]) {
                        sh "cp \$ENV_FILE .env"
                    }
                    sh "${VENV_PATH}/bin/pip install -r requirements.txt"
                }
            }
        }
        stage('Test: kimyejin') {
            when { expression { env.BRANCH_NAME.equalsIgnoreCase('kimyejin') } }
            steps { executeTest("tests/test_compute", "kimyejin") }
        }

        stage('Test: kimyoojin') {
            when { expression { env.BRANCH_NAME.equalsIgnoreCase('kimyoojin') } }
            steps { executeTest("tests/test_network", "kimyoojin") }
        }

        stage('Test: kanghaelee') {
            when { expression { env.BRANCH_NAME.equalsIgnoreCase('kanghaelee') } }
            steps { executeTest("tests/test_object_storage", "kanghaelee")
                    executeTest("tests/test_object_storage_e2e", "kanghaelee") }
        }

        stage('Test: SONWOOJIN') {
            when { expression { env.BRANCH_NAME.equalsIgnoreCase('SONWOOJIN') } }
            steps {
                    script {
                catchError(buildResult: 'SUCCESS', stageResult: 'FAILURE') {
                    executeTest("tests/test_network/test_network.py", "SONWOOJIN")}
                catchError(buildResult: 'SUCCESS', stageRecsult: 'FAILURE') {
                    executeTest("tests/test_network/test_network_e2e/", "SONWOOJIN")}
                catchError(buildResult: 'SUCCESS', stageResult: 'FAILURE') {
                    executeTest("tests/test_network/test_nic_perf.py", "SONWOOJIN")}
                }
            }  
        }
        stage('Test: LeeHongJoo') {
            when { expression { env.BRANCH_NAME.equalsIgnoreCase('LeeHongJoo') } }
            steps { executeTest("tests/test_block_storage", "LeeHongJoo") }
        }

        stage('Test: main') {
            when { expression { env.BRANCH_NAME.equalsIgnoreCase('main') } }
            steps { executeTest("tests", "main") }
        }
    }

    post {
        always {
            junit allowEmptyResults: true, testResults: 'test_results_*.xml'
            allure includeProperties: false, results: [[path: 'allure-results']]
            archiveArtifacts artifacts: 'reports/**', allowEmptyArchive: true
        }
    }
}

def executeTest(testPath, userName) {
    withEnv(["PYTHONPATH=${WORKSPACE}"]) {
        sh """
        xvfb-run --auto-servernum --server-args="${VIRTUAL_DISPLAY_ARGS}" \
        ${VENV_PATH}/bin/python -m pytest ${testPath} \
        -v --maxfail=50 \
        --junitxml=test_results_${userName}.xml \
        --alluredir=allure-results
        """
    }
}