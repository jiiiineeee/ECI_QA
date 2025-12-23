import requests
from config.sample_config import Config

class UserAPI:
    def __init__(self,accessToken=None):
        self.test_url = f"{Config.TEST_URL}"
        if accessToken:
            self.headers ={
                "Authorization":f"Bearer {accessToken}"
            }
        else:
            self.headers={
                "Authorization":f"Bearer {Config.ACCESS_TOKEN}"
            }
            
  