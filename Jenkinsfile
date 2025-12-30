pipeline {
    agent { dockerfile {
        args '-u root'
    } }

    environment {
        VENV_DIR = '.venv'
        VIRTUAL_DISPLAY_ARGS = '-screen 0 1920x1080x24'
    }

    stages {
        stage('Clean Workspace') {
            steps {
                // 작업 공간의 모든 파일을 삭제합니다.
                cleanWs() 
            }
        }
        stage('Checkout') {
            steps {
                echo '코드 가져오는 중...'
                script {
                    def branchToCheckout = env.BRANCH_NAME ?: 'SONWOOJIN' 
                    
                    git url: 'https://kdt-gitlab.elice.io/qa_track/class_02/qa-project2/team_1/team1_eci_project.git', 
                        branch: branchToCheckout,
                        credentialsId: 'gooreumi' 
                }
            }
        } // stage('Checkout') 닫기

        stage('Set up Python Environment') {
            steps {
                echo "가상환경 생성 및 의존성 설치중..."
                sh '''#!/bin/bash
                    whoami
                    env
                    /opt/venv/bin/python3 --version
                    /opt/venv/bin/pip list
                '''
            }
        }

        stage('Run Specific Tests (kanghaelee)') {
            when {
                branch 'kanghaelee'
            }
            steps {
                echo "테스트 실행 중: kanghaelee 브랜치"
                withEnv(['CI_MODE=true']) {
                    sh '''
                    . $VENV_DIR/bin/activate
                    xvfb-run --auto-servernum --server-args="$VIRTUAL_DISPLAY_ARGS" \
                        python -m pytest tests/test_network \
                        -v --maxfail=30 --disable-warnings \
                        --junitxml=test_results_user_a.xml \
                        --alluredir=allure-results
                    '''
                }
            }
            post {
                always {
                    junit 'test_results_SWJ.xml'
                    allure includeProperties: false, jdk: '', results: [[path: 'allure-results']]
                }
            }
        }

        stage('Run Specific Tests (SONWOOJIN)') {
            when {
                branch 'SONWOOJIN'
            }
            steps {
                echo "테스트 실행 중: SONWOOJIN 브랜치"
                withEnv(['CI_MODE=true']) {
                    sh '''
                    . $VENV_DIR/bin/activate
                    xvfb-run --auto-servernum --server-args="$VIRTUAL_DISPLAY_ARGS" \
                        python -m pytest tests/test_network/test.network.py \
                        -v --maxfail=30 --disable-warnings \
                        --junitxml=test_results_user_a.xml \
                        --alluredir=allure-results
                    '''
                }
            }
            post {
                always {
                    junit 'test_results_SONWOOJIN.xml'
                    allure includeProperties: false, jdk: '', results: [[path: 'allure-results']]
                }
            }
        }
   
        stage('Run Specific Tests (LeeHongJoo)') {
            when {
                branch 'LeeHongJoo'
            }
            steps {
                echo "테스트 실행 중: LeeHongJoo 브랜치"
                withEnv(['CI_MODE=true']) {
                    sh '''
                    . $VENV_DIR/bin/activate
                    xvfb-run --auto-servernum --server-args="$VIRTUAL_DISPLAY_ARGS" \
                        python -m pytest tests/test_block_storage \
                        -v --maxfail=30 --disable-warnings \
                        --junitxml=test_results_user_a.xml \
                        --alluredir=allure-results
                    '''
                }
            }
            post {
                always {
                    junit 'test_results_LeeHongJoo.xml'
                    allure includeProperties: false, jdk: '', results: [[path: 'allure-results']]
                }
            }
        }

        stage('Run Specific Tests (kimyejin)') {
            when {
                branch 'kimyejin'
            }
            steps {
                echo "테스트 실행 중: kimyejin 브랜치 "
                withEnv(['CI_MODE=true']) {
                    sh '''
                    . $VENV_DIR/bin/activate
                    xvfb-run --auto-servernum --server-args="$VIRTUAL_DISPLAY_ARGS" \
                        python -m pytest tests/test_compute \
                        -v --maxfail=30 --disable-warnings \
                        --junitxml=test_results_user_a.xml \
                        --alluredir=allure-results
                    '''
                }
            }
            post {
                always {
                    junit 'test_results_kimyejin.xml'
                    allure includeProperties: false, jdk: '', results: [[path: 'allure-results']]
                }
            }
        }
        
        stage('Run Specific Tests (kimyoojin)') {
            when {
                branch 'kimyoojin'
            }
            steps {
                echo "테스트 실행 중: kimyoojin 브랜치"
                withEnv(['CI_MODE=true']) {
                    sh '''
                    . $VENV_DIR/bin/activate
                    xvfb-run --auto-servernum --server-args="$VIRTUAL_DISPLAY_ARGS" \
                        python -m pytest tests/test_network \
                        -v --maxfail=30 --disable-warnings \
                        --junitxml=test_results_user_a.xml \
                        --alluredir=allure-results
                    '''
                }
            }
            post {
                always {
                    junit 'test_results_kimyoojin.xml'
                    allure includeProperties: false, jdk: '', results: [[path: 'allure-results']]
                }
            }
        }
        stage('Run Full Regression Tests') {
            when {
                anyOf {
                    branch 'main'
                }
            }
            steps {
                echo "테스트 실행 중: 전체 테스트 스위트 실행"
                withEnv(['CI_MODE=true']) {
                    sh '''
                    . $VENV_DIR/bin/activate
                    xvfb-run --auto-servernum --server-args="$VIRTUAL_DISPLAY_ARGS" \
                        python -m pytest tests \
                        -v --maxfail=30 --disable-warnings \
                        --junitxml=test_results_user_a.xml \
                        --alluredir=allure-results
                        '''
                }
            }
            post {
                always {
                    junit 'test_results_main.xml'
                    allure includeProperties: false, jdk: '', results: [[path: 'allure-results']]
                }
            }
        }

    } // stages 닫기

    post {
        success {
            echo "✅ 테스트 성공."
        }
        failure {
            echo "❌ 테스트 실패."
        }
    }

} // pipeline 닫기