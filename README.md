## Gooreumi

완벽한 IaaS는 거저 주어지지 않기에,
우리는 오늘도 ECI의 복잡한 트래픽 속을 처절하게 구르며 코드를 쌓아 올립니다.

(#우리가굴러야클라우드가_산다 #고생끝에_자동화가_온다)

💬 팀원 소개
- **팀장** 강해리  
- 손우진  
- 김예진  
- 김유진  
- 이홍주 


## 프로젝트 개요

본 프로젝트는 사내 클라우드 서비스 **ECI (Elice Cloud Infrastructure)** 의 서비스 안정성 검증을 위한 자동화 테스트 및 성능 테스트 프로젝트입니다.

- 문서가 없는 환경에서 **API를 직접 분석(Reverse Engineering)** 하고  
- 실제 사용자 흐름을 기반으로 **UI + API 통합 자동화(E2E)** 를 구성하며  
- 상용 서비스 관점의 **품질 목표(SLO)** 를 수치로 검증하는 것을 목표로 합니다.


## 프로젝트 목표

- ECI 핵심 리소스(VM, Network, Public IP 등)에 대한 **API 자동화 테스트 구축**
- Selenium을 활용한 **인증 토큰 자동 추출 및 재사용 구조 설계**
- pytest 기반 **확장 가능한 테스트 프레임워크 구성**
- JMeter를 이용한 **동시 사용자 50명 기준 성능 검증**
- CI 환경에서도 동일하게 실행 가능한 **자동화 파이프라인 확보**


## 기술 스택

- **Language**: Python 3.14+
- **Test Framework**: pytest
- **UI Automation**: Selenium
- **API Test**: requests
- **Performance Test**: Apache JMeter
- **CI/CD**: Jenkins
- **Environment**: Docker, Linux (Headless Chrome)


## 테스트 커버리지

- **API**
  - 가상 머신(VM)
  - 네트워크
  - 공인 IP
  - 방화벽 규칙
  - 정상 / 4xx 오류 케이스

- **E2E**
  - 로그인
  - 토큰 발급
  - 핵심 페이지 접근

- **성능**
  - VM 생성 API
  - 동시 사용자 50명 기준
  - Error Rate < 1%
  - P95 Latency < 2s


## 시작하기

### 1. 필수 요구사항
* Python 3.13+ (권장: 3.14)
* pip
* 가상 환경(venv) 권장
* Chrome 브라우저 (webdriver-manager 통해 자동 드라이버 설정)


### 2. 설치 및 실행 방법
1. 사전 준비
* Windows
```
# 가상 환경 생성
python -m venv venv 

# 활성화
venv\Scripts\activate

# 패키지 설치
pip install -r requirements.txt
```


* MAC
```
# 가상 환경 생성
python3 -m venv venv

# 활성화
source venv/bin/activate

# 패키지 설치
pip install -r requirements.txt
```

2. 실행 방법
```
* 테스트 코드 실행
pytest -v -s tests/test_samplecode.py
```