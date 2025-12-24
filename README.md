# Gooreumi
- - -

## 프로젝트 목표
- - -

## 기술 스택
- - -

## 테스트 커버리지
- - -

## 시작하기
- - -
### 1.필수 요구사항
* Python 3.13+ (권장: 3.14)
* pip
* 가상 환경(venv) 권장
* Chrome 브라우저 (webdriver-manager 통해 자동 드라이버 설정)


### 2.설치 및 실행 방법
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