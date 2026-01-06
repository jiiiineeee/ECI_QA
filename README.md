# ☁️ Gooreumi — ECI Automation Project

> **완벽한 IaaS는 거저 주어지지 않기에,**
> 우리는 오늘도 ECI의 복잡한 트래픽 속을
> 처절하게 구르며 코드를 쌓아 올립니다.
>
> `#우리가굴러야클라우드가_산다`
> `#고생끝에_자동화가_온다`

---

## 🔹 팀 구성

| 역할 | 이름  |
| --  | ---  |
| 팀장 | 강해리 |
| 팀원 | 손우진 |
| 팀원 | 김예진 |
| 팀원 | 김유진 |
| 팀원 | 이홍주 |

---

## 🔹 프로젝트 개요

프로젝트 기간: 2025.12.19 ~ 2026.01.07

본 프로젝트는 사내 클라우드 서비스
**ECI (Elice Cloud Infrastructure)** 의 **안정성과 신뢰성 검증**을 목표로 한
**QA 자동화 및 성능 테스트 프로젝트**입니다.

문서가 충분하지 않은 환경에서

* API를 직접 분석하며(**Reverse Engineering**)
* 실제 사용자 흐름을 기준으로 **UI + API 통합 자동화(E2E)** 를 구성하고
* 상용 서비스 관점의 **품질 목표(SLO)** 를 수치로 검증합니다.

단순한 기능 확인이 아니라,
**“이 서비스는 어디까지 안정적으로 동작하는가”**를 증명하는 프로젝트입니다.

---

## 🔹 프로젝트 목표

* ECI 핵심 리소스(**VM / Network / Public IP 등**) API 자동화
* Selenium 기반 **인증 토큰 자동 추출 및 재사용 구조 설계**
* pytest 기반 **확장 가능한 테스트 프레임워크 구성**
* JMeter 기반 **동시 사용자 50명 성능 검증**
* CI 환경에서도 동일하게 동작하는 **자동화 파이프라인 구축**

---
## 🔹 주요 성과

- 작성해야함

---

## 🔹 기술 스택

| 구분               | 기술                            |
| ---------------- | ------------------------------- |
| Language         | Python 3.14+                    |
| Test Framework   | pytest                          |
| UI Automation    | Selenium                        |
| API Test         | requests                        |
| Performance Test | Apache JMeter                   |
| CI/CD            | Jenkins                         |
| Environment      | Docker & Docker-compose, Linux (Headless Chrome)
| Reports          | Allure                          |
| Tools & Utils    | ngrok, Postman

---

## 🔹 테스트 범위

### API 테스트

* 가상 머신(VM)
* 네트워크
* 공인 IP
* 방화벽 규칙
* 정상 케이스 / 4xx 오류 케이스

### E2E 테스트

* 로그인
* 인증 토큰 발급
* 핵심 페이지 접근 흐름 검증

### 성능 테스트

* VM 생성 API
* 동시 사용자 **50명**
* **Error Rate < 1%**
* **P95 Latency < 2s**

## 🔹 테스트 결과 요약

| **항목** | **결과** |
| --- | --- |
| **E2E 테스트** | **56개** |
| **API 테스트** | **92개** |

---
## 🔹 실행 가이드

### 1️⃣ 사전 요구사항

* Python 3.13+ (권장: 3.14)
* pip
* 가상 환경(venv) 사용 권장
* Chrome 브라우저
  *(webdriver-manager를 통한 드라이버 자동 설정)*
* Allure CLI - 테스트 결과 리포트 시각화
* 요구 라이브러리: `requirements.txt` 참조

---

### 2️⃣ 설치

#### Windows

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

#### macOS

```
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

### 3️⃣ 실행

```
pytest -v -s tests/test_samplecode.py
```

---

## 🗂 프로젝트 구조

```
team1_eci_project/
├─ api/
│  └─ network_api.py              # API 호출 래퍼 (session 외부 주입)
│
├─ config/
│  └─ config.py                   # 환경/URL/공통 설정 및 assert
│
├─ data/
│  ├─ block_payloads.py           # Block Storage API 요청용 JSON 데이터 템플릿
│  ├─ compute_payloads.py         # VM 생성 및 제어용 API 요청 데이터
│  ├─ network_payloads.py         # NIC, VNET, Subnet 등 네트워크 자원 생성 데이터
│  └─ object_payloads.py          # Bucket 및 Object 관리용 API 데이터
│
├─ pages/                         # Page Object Model (POM) 기반 UI 객체 레이어
│  ├─ base_page.py                # 공통 wait / action / util
│  ├─ login_page.py               # 사용자 인증 및 로그인 시나리오 구현
│  ├─ main_page.py                # 실제 로그인 플로우 기반 토큰 추출
│  ├─ compute_page.py             # 가상 머신 리스트 및 상세 제어 POM
│  ├─ firewall_rule_page.py       # 방화벽 설정 POM
│  └─ public_ip_page.py           # 공인 IP 할당 및 연결 관리 POM
│
│
├─ reports/                       # 테스트 결과 리포트 저장
│  ├─ logs/                       # 로그 파일 저장
│                  
├─ tests/
│  ├─ conftest.py                 # 전역 fixture (browser, auth, api)
│  │
│  ├─ test_block_storage/
│  │  └─ test_block_storage_e2e/
│  ├─ test_compute/
│  │  └─ test_compute_e2e/
│  ├─ test_network/
│  │  └─ test_network_e2e/
│  └─ test_object_storage/
│     └─ test_object_storage_e2e/
│
├─ utils/
│  ├─ locator.py                  # UI Locator 중앙 관리
│  ├─ logger.py                   # 공통 로깅 유틸
│  └─ utils.py                    # 공통 헬퍼 함수
│
├─ .env                           # 계정 정보 및 API Key 등 보안 민감 환경 변수 관리        
├─ docker-compose.yml             # Jenkins, Selenium 등 앱 환경 통합 실행 설정
├─ Dockerfile                     # Python 3.14+ 및 테스트 의존성 환경 이미지 빌드 설정
├─ Jenkinsfile                    # CI/CD 파이프라인 (빌드-테스트-리포트) 정의
├─ pytest.ini                     # Pytest 설정 (경로, 로그 포맷, 기본 실행 옵션)      
├─ requirements.txt               # 프로젝트 라이브러리 목록 
└─ README.md
```

## 🔹 트러블 슈팅
- **비동기 리소스 활성화 대기 로직**
  - **문제 상황**: 리소스 생성 지연으로 인해 오브젝트 스토리지 e2e 테스트 실패율 15.4% 발생
  - **해결 방법**: 상태 체크 폴링 로직을 도입하여 Active 상태 확인 시까지 동적으로 대기
  - **결과**: 테스트 통과율 **84.6% → 100%로 상향.**
  - [🔗 비동기 리소스 활성화 대기 로직](https://kdt-gitlab.elice.io/qa_track/class_02/qa-project2/team_1/team1_eci_project/-/wikis/%EB%B9%84%EB%8F%99%EA%B8%B0-%EB%A6%AC%EC%86%8C%EC%8A%A4-%ED%99%9C%EC%84%B1%ED%99%94-%EB%8C%80%EA%B8%B0-%EB%A1%9C%EC%A7%81)

