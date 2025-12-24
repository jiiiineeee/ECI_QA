import requests
from config.sample_config import Config

class UserAPI:
    def __init__(self, accessToken=None):
        self.test_url = f"{Config.TEST_URL}"
        if accessToken:
            self.headers = {
                "Authorization": f"Bearer {accessToken}"
            }   
        else:
            self.headers = {
                "Authorization": f"Bearer {Config.ACCESS_TOKEN}"
            }


    def get_users(self, page=1):
        endpoint = f"{self.test_url}/users"
        params = {"page": page}
        
        # 헤더 추가: 크롬 브라우저인 척 위장하기
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }
        
        # headers=headers 옵션 추가
        response = requests.get(endpoint, params=params, headers=headers)
        
        # 디버깅
        if response.status_code != 200:
            print(f"\n[Error Response] {response.text}")
            
        return response
    
    
