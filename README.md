# ☁️ Gooreumi — ECI Automation Project
ECI (Elice Cloud Infrastructure)는 ECI Portal은 가상 머신(VM), 스토리지, 네트워크, 클러스터 등 
클라우드 인프라 자원을 통합 관리하는 웹 기반 사용자 대시보드입니다.


## 🔹 프로젝트 개요

- **기간**: 2025.12.19 ~ 2026.01.07
- **대상**: 🔗 [ECI Portal - Elice Cloud Infrastructure](https://qatrack.elice.io/eci/home)

API를 직접 분석하며(**Reverse Engineering**)
실제 사용자 흐름을 기준으로 **UI + API 통합 자동화(E2E)** 를 구성하고
상용 서비스 관점의 **품질 목표(SLO)** 를 수치로 검증합니다.

<br>

## 🔹 프로젝트 목표

- ECI 핵심 리소스(**VM / Network / Public IP 등**) API 자동화
- Selenium 기반 **인증 토큰 자동 추출 및 재사용 구조 설계**
- pytest 기반 **확장 가능한 테스트 프레임워크 구성**
- JMeter 기반 **성능 검증**
- CI 환경에서도 동일하게 동작하는 **자동화 파이프라인 구축**

<br>

## 🔹 프로젝트 일정

| 일차 | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 | 11 | 12 |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 요구사항 분석 및 TC 설계 | ✔ | ✔ |  |  |  |  |  |  |  |  |  |  |
| API 자동화 구현 |  |  | ✔ | ✔ |  |  |  |  |  |  |  |  |
| UI / E2E 자동화 |  |  |  |  | ✔ | ✔ | ✔ | ✔ |  |  |  |  |
| 성능 테스트 |  |  |  |  |  |  |  |  | ✔ | ✔ |  |  |
| 리팩토링 및 안정화 |  |  |  |  |  |  |  |  |  | ✔ | ✔ |  |
| 문서화 및 발표 준비 |  |  |  |  |  |  |  |  |  |  | ✔ | ✔ |

<br>

## 🔹 주요 성과

| 자동화 항목 | 자동화 성공 개수 |
| --- | --- |
| **E2E 테스트** | **56개** |
| **API 테스트** | **92개** |
| **테스트 성공률** | **90%** |

<br>

## 🔹 기술 스택

| 구분 | 기술 |
|---|---|
| Language | ![Python](https://img.shields.io/badge/Python-3.14+-3776AB?logo=python&logoColor=white) |
| Test Framework | ![pytest](https://img.shields.io/badge/pytest-Test_Framework-0A9EDC?logo=pytest&logoColor=white) |
| UI Automation | ![Selenium](https://img.shields.io/badge/Selenium-UI_Automation-43B02A?logo=selenium&logoColor=white) |
| API Test | ![requests](https://img.shields.io/badge/requests-API_Test-000000?logo=python&logoColor=white) |
| Performance Test | ![Apache JMeter](https://img.shields.io/badge/Apache%20JMeter-Performance-D22128?logo=apachejmeter&logoColor=white) |
| CI / CD | ![Jenkins](https://img.shields.io/badge/Jenkins-CI/CD-D24939?logo=jenkins&logoColor=white) |
| Environment / Infra | ![Docker](https://img.shields.io/badge/Docker-Container-2496ED?logo=docker&logoColor=white) ![Linux](https://img.shields.io/badge/Linux-Headless_Chrome-FCC624?logo=linux&logoColor=black) |
| Reports | ![Allure](https://img.shields.io/badge/Allure-Reports-FF4F64?logo=allure&logoColor=white) |
| Dev / Test Tools | ![Postman](https://img.shields.io/badge/Postman-API-FF6C37?logo=postman&logoColor=white) ![ngrok](https://img.shields.io/badge/ngrok-Tunnel-1F1E37?logo=ngrok&logoColor=white) |

<br>

## 🔹 테스트 범위

### API 테스트

- 가상 머신(VM)
- 네트워크
- 공인 IP
- 방화벽 규칙
- 정상 케이스 / 4xx 오류 케이스
<br>🔗 [API 명세서](https://docs.google.com/spreadsheets/d/1ajYsURB0RenYcM8STlMpXUTmhvQoXOP_HTYKwnCIV9k/edit?usp=sharing)

### E2E 테스트

- 로그인
- 인증 토큰 발급

### 성능 테스트

- VM 생성 API
- 동시 사용자 **50명**
- **Error Rate < 1%**
- **P95 Latency < 2s**

<br>

## 🔹 실행 가이드

### 1️⃣ 사전 요구사항

- Python 3.13+ (권장: 3.14)
- pip
- 가상 환경(venv) 사용 권장
- Chrome 브라우저
*(webdriver-manager를 통한 드라이버 자동 설정)*
- Allure CLI - 테스트 결과 리포트 시각화
- 요구 라이브러리: `requirements.txt` 참조

### 2️⃣ 설치

### Windows

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### macOS

```
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3️⃣ 실행

```
pytest -v -s tests/test_samplecode.py
```

<br>

## 🔹 프로젝트 구조

```
team1_eci_project/
├─ docs/                          # README 내 첨부파일
│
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
│  └─ logs/                       # 로그 파일 저장 (테스트 시 로그 생성)
│
├─ tests/
│  ├─ conftest.py                 # 전역 fixture (browser, auth, api)
│  ├─ test_error_response.py	  # 공통 예외 케이스 API 테스트
│  │
│  ├─ test_block_storage/         # 블록 스토리지 API 테스트
│  ├─ test_block_storage_e2e/     # 블록 스토리지 E2E 테스트
│  ├─ test_compute/               # 컴퓨트 API 테스트
│  ├─ test_compute_e2e/           # 컴퓨트 E2E 테스트
│  ├─ test_network/               # 네트워크 API 테스트
│  ├─ test_network_e2e/           # 네트워크 E2E 테스트
│  ├─ test_object_storage/        # 오브젝트 스토리지 API 테스트
│  └─test_object_storage_e2e/     # 오브젝트 스토리지 E2E 테스트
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

<br>

## 🔹 시연 영상

[![자동화 시연 영상](https://img.youtube.com/vi/PVYIjQ2e_5A/0.jpg)](https://youtu.be/PVYIjQ2e_5A)

<br>

## 🔹 트러블 슈팅

- **비동기 리소스 활성화 대기 로직**
    - **문제 상황**: 리소스 생성 지연으로 인해 오브젝트 스토리지 e2e 테스트 실패율 15.4% 발생
    - **해결 방법**: 상태 체크 폴링 로직을 도입하여 Active 상태 확인 시까지 동적으로 대기
    - **결과**: 테스트 통과율 **84.6% → 100%로 상향.**
    - [🔗 비동기 리소스 활성화 대기 로직](https://kdt-gitlab.elice.io/qa_track/class_02/qa-project2/team_1/team1_eci_project/-/wikis/%EB%B9%84%EB%8F%99%EA%B8%B0-%EB%A6%AC%EC%86%8C%EC%8A%A4-%ED%99%9C%EC%84%B1%ED%99%94-%EB%8C%80%EA%B8%B0-%EB%A1%9C%EC%A7%81)
<br>

- **네트워크 API Negative 테스트 불일치 문제 분석 및 안정화 개선**
    - **문제 상황**: API 명세와 실제 동작 불일치로 Negative 테스트에서 flaky 실패 발생
    - **해결 방법**: 실제 API 동작 기준으로 오류 코드 재정의 및 에러 원인 코드까지 검증
    - **결과**: 로컬·CI 환경 모두에서 안정적인 Negative 테스트 구조 확보
    - [🔗 네트워크 API Negative 테스트 불일치 문제 분석 및 안정화 개선](https://kdt-gitlab.elice.io/qa_track/class_02/qa-project2/team_1/team1_eci_project/-/wikis/%EB%84%A4%ED%8A%B8%EC%9B%8C%ED%81%AC-API-Negative-%ED%85%8C%EC%8A%A4%ED%8A%B8-%EB%B6%88%EC%9D%BC%EC%B9%98-%EB%AC%B8%EC%A0%9C-%EB%B6%84%EC%84%9D-%EB%B0%8F-%EC%95%88%EC%A0%95%ED%99%94-%EA%B0%9C%EC%84%A0)
<br>

- **파일 수정 권한 없음으로 인한 jemter 성능테스트 실패시 수정 방안**
    - **문제 상황**: CI/CD 구축 시 파일 수정 권한 획득 실패로 인한 Jmeter 성능테스트 불가능
    - **해결 방법**: Docker-compose로 Docker,Jenkins 정보 명시 후 이미지 구축 및, 터미널 명령어를 통한 권한 부여
    - **결과**: 테스트 안정화 및 로컬 및 CI 환경 일치
    - [🔗 파일 수정 권한 없음으로 인한 jemter 성능테스트 실패시 수정 방안](https://kdt-gitlab.elice.io/qa_track/class_02/qa-project2/team_1/team1_eci_project/-/wikis/CI/%ED%8C%8C%EC%9D%BC-%EC%88%98%EC%A0%95-%EA%B6%8C%ED%95%9C-%EC%97%86%EC%9D%8C%EC%9C%BC%EB%A1%9C-%EC%9D%B8%ED%95%9C-jemter-%EC%84%B1%EB%8A%A5%ED%85%8C%EC%8A%A4%ED%8A%B8-%EC%8B%A4%ED%8C%A8%EC%8B%9C-%EC%88%98%EC%A0%95-%EB%B0%A9%EC%95%88)
<br>

- **테스트 사전 조건 준비 및 종료 시 정리**
    - **문제 상황**: 블록스토리지가 준비됨 상태가 되지 않아 테스트가 실패하거나 종료 후 리소스 정리가 불완전하게 되어어 다른 테스트나 리소스에 영향을 줌
    - **해결 방법**: fixture에 블록스토리지가 준비됨 상태가 될 때까지 확인하고 테스트가 끝난 뒤에 차례대로 확실하게 리소스를 삭제하도록 구현
    - **결과**: 테스트 안정화 및 리소스 정리로 인해 테스트 환경 관리가 쉬워짐짐
    - [🔗 테스트 사전 조건 준비 및 종료 후 리소스 정리](https://kdt-gitlab.elice.io/qa_track/class_02/qa-project2/team_1/team1_eci_project/-/wikis/%ED%85%8C%EC%8A%A4%ED%8A%B8-%EC%82%AC%EC%A0%84-%EC%A1%B0%EA%B1%B4-%EC%A4%80%EB%B9%84-%EB%B0%8F-%EC%A2%85%EB%A3%8C-%ED%9B%84-%EB%A6%AC%EC%86%8C%EC%8A%A4-%EC%A0%95%EB%A6%AC)
<br>

- **E2E 테스트 자동화 프로세스 내 자원 생성 대기 로직 최적화**
  - **문제 상황**: VM 생성 E2E 테스트 중, 블록 스토리지 생성 단계에서 TimeoutException 및 테스트 실패(Fail) 발생
  - **해결 방법**: 비동기 UI 처리 로직 추가
  - **결과**: 테스트 안정성 확보와 테스트 수행 시간 최적화 
  - [🔗 E2E 테스트 자동화 프로세스 내 자원 생성 대기 로직 최적화](https://kdt-gitlab.elice.io/qa_track/class_02/qa-project2/team_1/team1_eci_project/-/wikis/E2E-%ED%85%8C%EC%8A%A4%ED%8A%B8-%EC%9E%90%EB%8F%99%ED%99%94-%ED%94%84%EB%A1%9C%EC%84%B8%EC%8A%A4-%EB%82%B4-%EC%9E%90%EC%9B%90-%EC%83%9D%EC%84%B1-%EB%8C%80%EA%B8%B0-%EB%A1%9C%EC%A7%81-%EC%B5%9C%EC%A0%81%ED%99%94)

# 🔹 향후 계획
- **부하 테스트 확장**: JMeter를 활용하여 다수의 사용자가 동시에 리소스를 생성할 때의 성능 검증 추가
- **동적 요소 대응을 위한 선택자 최적화**: 자주 변경되는 Locator로 인해 발생하는 Flaky 테스트를 방지하고자, 고유 ID 및 불변 속성 중심의 정적 선택자로 개선하여 테스트 신뢰도를 확보


<br>

## 🔹 팀 구성

| 역할 | 이름 | 이메일 주소 |
| --- | --- | --- |
| 팀장 | 강해리 | kanghaelee@naver.com |
| 팀원 | 손우진 | srgr25@naver.com |
| 팀원 | 김예진 | kyj99499@naver.com
| 팀원 | 김유진 | newdn@naver.com |
| 팀원 | 이홍주 | dlghdwn13579@naver.com |
