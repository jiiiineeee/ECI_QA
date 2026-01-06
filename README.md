# ☁️ Gooreumi — ECI Automation Project

> **완벽한 IaaS는 거저 주어지지 않기에,**
> 우리는 오늘도 ECI의 복잡한 트래픽 속을
> 처절하게 구르며 코드를 쌓아 올립니다.
>
> `#우리가굴러야클라우드가_산다`
> `#고생끝에_자동화가_온다`

---

## 👥 팀 구성

| 역할 | 이름  |
| -- | --- |
| 팀장 | 강해리 |
| 팀원 | 손우진 |
|    | 김예진 |
|    | 김유진 |
|    | 이홍주 |

---

## 🧭 프로젝트 개요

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

## 🎯 프로젝트 목표

* ECI 핵심 리소스(**VM / Network / Public IP 등**) API 자동화
* Selenium 기반 **인증 토큰 자동 추출 및 재사용 구조 설계**
* pytest 기반 **확장 가능한 테스트 프레임워크 구성**
* JMeter 기반 **동시 사용자 50명 성능 검증**
* CI 환경에서도 동일하게 동작하는 **자동화 파이프라인 구축**

---

## 🛠 기술 스택

| 구분               | 기술                              |
| ---------------- | ------------------------------- |
| Language         | Python 3.14+                    |
| Test Framework   | pytest                          |
| UI Automation    | Selenium                        |
| API Test         | requests                        |
| Performance Test | Apache JMeter                   |
| CI/CD            | Jenkins                         |
| Environment      | Docker, Linux (Headless Chrome) |

---

## 🧪 테스트 범위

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

---

## 🚀 실행 가이드

### 1️⃣ 사전 요구사항

* Python 3.13+ (권장: 3.14)
* pip
* 가상 환경(venv) 사용 권장
* Chrome 브라우저
  *(webdriver-manager를 통한 드라이버 자동 설정)*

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
│  ├─ block_payloads.py
│  ├─ compute_payloads.py
│  ├─ network_payloads.py
│  └─ object_payloads.py
│
├─ pages/
│  ├─ base_page.py                # 공통 wait / action / util
│  ├─ login_page.py
│  ├─ main_page.py                # 실제 로그인 플로우 기반 토큰 추출
│  ├─ compute_page.py
│  ├─ firewall_rule_page.py
│  └─ public_ip_page.py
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
├─ .env
├─ Dockerfile
├─ Jenkinsfile
├─ pytest.ini
├─ requirements.txt
└─ README.md
```