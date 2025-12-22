import pytest
from api.sample_api import UserAPI

def test_get_users_list_success():
    user_api = UserAPI()
    
    # API 호출
    response = user_api.get_users()
    
    # 1. 상태 코드 검증
    assert response.status_code == 200
    
    # 2. 데이터 검증
    data = response.json()
    
    # 리스트(List) 타입인지 확인
    assert isinstance(data, list)
    # 데이터가 1개 이상 있는지 확인
    assert len(data) > 0
    
    # 첫 번째 유저의 이름 출력 (name 키 사용)
    print(f"\n성공! 첫 번째 유저 이름: {data[0]['name']}")