import requests
from config.config import Config
import os
from data import network_payloads

class NetworkAPI:
    def __init__(self, session):
        self.session = session
        self.BASE_URL = f"{self.session.BASE_URL}/network"
        self._name_count = 0
    
    def base_payload(self, **kwargs):
        payload = network_payloads.network_nic_payload()
        payload.update(kwargs)
        return payload

    def get_network_api(self, endpoint):
        return self.session.get(f"{self.BASE_URL}/{endpoint}")
    
    def post_network_api(self, endpoint, **kwargs):
        payload = self.base_payload(**kwargs)
        response = self.session.post(f"{self.BASE_URL}/{endpoint}", json=payload)
        print(f"Response JSON: {response.json()}") 
        return response
    
    def patch_network_api(self, endpoint, uuid, **kwargs):
        payload = self.base_payload(**kwargs)
        response = self.session.patch(f"{self.BASE_URL}/{endpoint}/{uuid}", json=payload)
        print(f"Response JSON: {response.json()}") 
        return response
    
    def delete_network_api(self, endpoint, uuid):
        response = self.session.delete(f"{self.BASE_URL}/{endpoint}/{uuid}")
        print(f"Response JSON: {response.json()}") 
        return response
    
    def get_uuid_name(self, endpoint, name):
        response = self.get_network_api(f"{endpoint}?skip=0&count=80")
        data = response.json()

        for i in data:
            if i.get("name") == name:
                return i.get("id")
        
        return None

    