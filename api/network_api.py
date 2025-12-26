import requests
from config.config import Config
import os
from data.common_network_payload import CommonNetworkPayload
class NetworkAPI:
    def __init__(self, session):
        self.session = session
        self.base_url = f"{self.session.base_url}/network"
        self._name_count = 0
    
    def base_payload(self, **kawrgs):
        payload = CommonNetworkPayload.payload
        payload.update(kawrgs)
        return payload

    def get_network_api(self, endpoint):
        return self.session.get(f"{self.base_url}/{endpoint}")
    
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
    