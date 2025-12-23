import requests
from config.config import Config
import os

class NetworkAPI:
    def __init__(self, session):
        self.session = session
        self.base_url = f"{self.session.base_url}/network"
        self._name_count = 0
    
    def base_payload(self, **kawrgs):
        payload = {
            "name": f"team1-test-nic{self._name_count}",
            "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "attached_subnet_id":"63eb39f1-1706-476c-aea4-c68a0fdfba72",
            "dr":"false"
        }
        payload.update(kawrgs)
        return payload

    def get_network_interface(self, endpoint, uuid):
        return self.session.get(f"{self.base_url}/{endpoint}/{uuid}")
    
    def post_network_api(self, endpoint, **kwargs):
        payload = self.base_payload(**kwargs)
        response = self.session.post(f"{self.base_url}/{endpoint}", json=payload)
        print(f"Response JSON: {response.json()}") 
        return response
    
    def patch_network_api(self, endpoint, uuid, **kwargs):
        payload = self.base_payload(**kwargs)
        response = self.session.patch(f"{self.base_url}/{endpoint}/{uuid}", json=payload)
        print(f"Response JSON: {response.json()}") 
        return response
    
    def delete_network_api(self, endpoint, uuid):
        response = self.session.delete(f"{self.base_url}/{endpoint}/{uuid}")
        print(f"Response JSON: {response.json()}") 
        return response
    