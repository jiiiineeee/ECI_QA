import pytest
from datetime import datetime

class TestNetworkError:
    @pytest.fixture(autouse=True)
    def setup(self, browser_open):
        self.get_uri = "?skip=0&count=20"
        self.payload = {
            "name":f"team1_error_test_{datetime.now().strftime('%y%m%d__%H:%M:%S')}",
            "network_cidr":"192.168.0.0/16"
        }

    def test_vn_422_error(self, network_api):
        try:
            self.payload["network_cidr"] = "192.168.0.0/1"
            response = network_api.post_network_api("virtual_network", **self.payload)
            if response.status_code not in [422]:
                print(response.status_code)
                raise Exception("422응답 실패")
        except Exception as e:
            raise e
        assert response.status_code == 422 

    def test_vn_409_error(self, network_api):
        list = []
        try:
            for i in range(6):
                response = network_api.post_network_api("virtual_network", **self.payload)
                last_response = response
                if response.status_code == 200:
                    resource_id = response.json().get("id")
                    list.append(resource_id)
                elif response.status_code == 409:
                    break

        finally:
            while list:
                list_pop = list.pop()
                network_api.delete_network_api("virtual_network",list_pop)

        assert last_response is not None
        assert last_response.status_code == 409
    
    def test_subnet_422_error(self, network_api, create_vn_uuid):
        try:
            self.payload["network_cidr"] = None
            self.payload["purpose"] = "nothing"
            response = network_api.post_network_api("subnet", **self.payload)
            if response.status_code not in [422]:
                print(response.status_code)
                raise Exception("422응답 실패")
        except Exception as e:
            raise e
        assert response.status_code == 422 
    
    def test_subnet_409_error(self, network_api, create_vn_uuid):
        try:
            self.payload["network_gw"] = "192.168.0.1/12"
            self.payload["attached_network_id"] = create_vn_uuid

            response = network_api.post_network_api("subnet", **self.payload)
            if response.status_code not in [409]:
                print(response.status_code)
                raise Exception("409응답 실패")
        except Exception as e:
            raise e
        assert response.status_code == 409

        
    def test_nic_422_error(self, network_api):
        try:
            self.payload["attached_subnet_id"] = "nothing"

            response = network_api.post_network_api("network_interface", **self.payload)
            if response.status_code not in [422]:
                print(response.status_code)
                raise Exception("409응답 실패")
        except Exception as e:
            raise e
        assert response.status_code == 422
    

    def test_nic_409_error(self, network_api, create_vn_uuid):
        try:
            self.payload["attached_network_id"] = create_vn_uuid
            self.payload["network_gw"]= "192.168.0.1/24"
            self.payload["attached_subnet_id"] = "63eb39f1-1706-476c-aea4-c68a0fdfba72"

            response = network_api.post_network_api("network_interface", **self.payload)
            if response.status_code not in [409]:        
                print(f"{response.status_code}")
                raise Exception("409응답 실패")
        except Exception as e:
            raise e
        assert response.status_code == 409