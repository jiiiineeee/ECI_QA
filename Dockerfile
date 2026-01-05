FROM jenkins/jenkins:lts
USER root
ENV DEBIAN_FRONTEND=noninteractive

### 1. 필수 패키지 및 Docker CLI 설치 (JMeter 실행용)
RUN apt-get update && apt-get install -y \
    python3 python3-pip python3-venv \
    curl wget unzip gnupg2 ca-certificates \
    libglib2.0-0 libnss3 xvfb xauth git \
    lsb-release sudo \
    --no-install-recommends && \
    mkdir -p /etc/apt/keyrings && \
    curl -fsSL https://download.docker.com/linux/debian/gpg | gpg --dearmor -o /etc/apt/keyrings/docker.gpg && \
    echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/debian $(lsb_release -cs) stable" > /etc/apt/sources.list.d/docker.list && \
    apt-get update && apt-get install -y docker-ce-cli && \
    apt-get clean && rm -rf /var/lib/apt/lists/*

### 2. Chrome 및 Chrome Driver 설치 (Selenium용)
RUN curl -fsSL https://dl.google.com/linux/linux_signing_key.pub | gpg --dearmor -o /usr/share/keyrings/google-chrome-keyring.gpg && \
    echo "deb [arch=amd64 signed-by=/usr/share/keyrings/google-chrome-keyring.gpg] http://dl.google.com/linux/chrome/deb/ stable main" > /etc/apt/sources.list.d/google-chrome.list && \
    apt-get update && \
    apt-get install -y google-chrome-stable --no-install-recommends && \
    CHROME_MAJOR_VERSION=$(google-chrome --version | cut -d ' ' -f 3 | cut -d '.' -f 1) && \
    CHROME_DRIVER_VERSION=$(curl -sS https://googlechromelabs.github.io/chrome-for-testing/LATEST_RELEASE_${CHROME_MAJOR_VERSION}) && \
    wget https://storage.googleapis.com/chrome-for-testing-public/${CHROME_DRIVER_VERSION}/linux64/chromedriver-linux64.zip -O /tmp/chromedriver.zip && \
    unzip /tmp/chromedriver.zip -d /usr/local/bin/ && \
    mv /usr/local/bin/chromedriver-linux64/chromedriver /usr/local/bin/ && \
    rm -rf /usr/local/bin/chromedriver-linux64 /tmp/chromedriver.zip && \
    chmod +x /usr/local/bin/chromedriver

### 3. Allure 커맨드라인 설치
RUN wget https://github.com/allure-framework/allure2/releases/download/2.24.1/allure-2.24.1.tgz -O /tmp/allure.tgz && \
    tar -zxvf /tmp/allure.tgz -C /opt/ && \
    ln -s /opt/allure-2.24.1/bin/allure /usr/local/bin/allure && \
    rm /tmp/allure.tgz

### 4. 가상환경 설정 및 권한 부여
ENV VIRTUAL_ENV=/opt/venv
RUN python3 -m venv $VIRTUAL_ENV
ENV PATH="$VIRTUAL_ENV/bin:$PATH"
RUN chown -R jenkins:jenkins /opt/venv && \
    echo "jenkins ALL=(ALL) NOPASSWD: ALL" >> /etc/sudoers

# 필수 젠킨스 플러그인 사전 설치
RUN jenkins-plugin-cli --plugins git workflow-aggregator credentials-binding junit allure-jenkins-plugin

USER jenkins
ENTRYPOINT ["/usr/bin/tini", "--", "/usr/local/bin/jenkins.sh"]

### Chrome 드라이버 설치 (위치 이동 및 정리)

#### 아래의 명령어를 터미널에 입력하시면 도커 이미지 빌드, 로컬 젠킨스 실행 가능합니다.

#----------------공용 Jenkins 이미지 빌드--------------------
# docker build -t gooreumi_team-jenkins:lts .
# (apt 오류가 난다면: docker build -t gooreumi_team-jenkins:lts --no-cache .)

#----------------로컬 Jenkins 실행-------------------------
# docker run -d -p 8080:8080 -p 50000:50000 \
#     -v jenkins_home:/var/jenkins_home \
#     --name gooreumi_team-jenkins gooreumi_team-jenkins:lts

#----------------컨테이너 멈추기-----------------------------
# docker stop gooreumi_team-jenkins

#----------------컨테DDI 컨테이너 다시 시작하기----------------------
# docker start gooreumi_team-jenkins