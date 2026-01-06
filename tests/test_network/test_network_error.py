import os
import pytest
from dotenv import load_dotenv
from datetime import datetime
from data.network_error_payloads import (
    INVALID_FIREWALL_RULE_CASES,
    INVALID_PUBLIC_IP_CASES,
    detach_public_ip_payload,
)
from config.config import Config



# ======================================================
# ======================================================
class TestNetworkError:
    @pytest.fixture(autouse=True)
    def setup(self, browser_open):
        self.get_uri = "?skip=0&count=20"
        self.payload = {
            "name":f"team1_error_test_{datetime.now().strftime('%y%m%d__%H:%M:%S')}",
            "network_cidr":"192.168.0.0/16"
        }

# ======================================================
# vnet_errors
# ======================================================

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
            for i in range(11):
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

# ======================================================
# subnet_errors
# ======================================================
    
    def test_subnet_422_error(self, network_api, create_vn_uuid):
        try:
            self.payload["network_cidr"] = None
            self.payload["purpose"] = "nothing"
            response = network_api.post_network_api("subnet", **self.payload)
            if response.status_code not in [422]:
                
                raise Exception("422응답 실패")
        except Exception as e:
            raise e
        assert response.status_code == 422 
    
    def test_subnet_409_error(self, network_api, create_vn_uuid):
        try:
            self.payload["network_gw"] = "192.168.0.1/12"
            self.payload["attached_network_id"] = create_vn_uuid["id"]

            response = network_api.post_network_api("subnet", **self.payload)
            if response.status_code not in [409]:
                
                raise Exception("409응답 실패")
        except Exception as e:
            raise e
        assert response.status_code == 409

# ======================================================
# nic_errors
# ======================================================

    def test_nic_422_error(self, network_api):
        try:
            self.payload["attached_subnet_id"] = "nothing"

            response = network_api.post_network_api("network_interface", **self.payload)
            if response.status_code not in [422]:
                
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
                raise Exception("409응답 실패")
        except Exception as e:
            raise e
        assert response.status_code == 409


# ======================================================
# helpers
# ======================================================

def virtual_network_url():
    return f"{Config.API_URL}/network/virtual_network/{Config.VNET_ID}"


def public_ip_url(public_ip_id=None):
    base = f"{Config.API_URL}/network/public_ip"
    return f"{base}/{public_ip_id}" if public_ip_id else base


def parse_json_or_fail(res, message):
    try:
        return res.json()
    except ValueError:
        pytest.fail(
            f"{message} | status={res.status_code}, body={res.text}"
        )


# ======================================================
# 409 Conflict
# ======================================================

class TestNetwork409:
    def test_patch_deleted_public_ip(self, api_client):
        # ER-409-09
        deleted_ip_id = os.getenv("DELETED_PUBLIC_IP_ID")
        assert deleted_ip_id

        res = api_client.patch(
            public_ip_url(deleted_ip_id),
            json=detach_public_ip_payload(),
        )

        body = parse_json_or_fail(res, "409 deleted public ip")
        assert res.status_code == 409
        assert body.get("code") == "unexpected_status"

    def test_delete_deleted_public_ip(self, api_client):
        # ER-409-10
        deleted_ip_id = os.getenv("DELETED_PUBLIC_IP_ID")
        assert deleted_ip_id

        res = api_client.delete(public_ip_url(deleted_ip_id))
        body = parse_json_or_fail(res, "409 deleted public ip")

        assert res.status_code == 409
        assert body.get("code") == "unexpected_status"

    def test_delete_attached_public_ip(self, api_client):
        # ER-409-11 (NIC attached)
        attached_ip_id = os.getenv("ATTACHED_PUBLIC_IP_ID")
        assert attached_ip_id

        res = api_client.delete(public_ip_url(attached_ip_id))
        body = parse_json_or_fail(res, "409 attached public ip")

        # 실제 서버 동작 기준
        assert res.status_code == 409
        assert body.get("code") == "unexpected_status"


# ======================================================
# 422 Unprocessable Entity
# ======================================================

class TestNetwork422:
    @pytest.mark.parametrize(
        "payload, expected_code",
        INVALID_FIREWALL_RULE_CASES,
    )
    def test_patch_virtual_network_invalid_firewall(
        self, api_client, payload, expected_code
    ):
        # ER-422-09, ER-422-10
        res = api_client.patch(
            virtual_network_url(),
            json=payload,
        )

        body = parse_json_or_fail(res, "422 firewall invalid payload")
        assert res.status_code == 422
        assert body.get("code") == expected_code

    @pytest.mark.parametrize(
        "payload, expected_code",
        INVALID_PUBLIC_IP_CASES,
    )
    def test_post_public_ip_invalid_payload(
        self, api_client, payload, expected_code
    ):
        # ER-422-11, ER-422-12
        if isinstance(payload, str):
            res = api_client.post(
                public_ip_url(),
                data=payload,
                headers={"Content-Type": "application/json"},
            )
        else:
            res = api_client.post(
                public_ip_url(),
                json=payload,
            )

        body = parse_json_or_fail(res, "422 public ip invalid payload")
        assert res.status_code == 422
        assert body.get("code") == expected_code


# ======================================================
# helpers
# ======================================================

def virtual_network_url():
    return f"{Config.API_URL}/network/virtual_network/{Config.VNET_ID}"


def public_ip_url(public_ip_id=None):
    base = f"{Config.API_URL}/network/public_ip"
    return f"{base}/{public_ip_id}" if public_ip_id else base


def parse_json_or_fail(res, message):
    try:
        return res.json()
    except ValueError:
        pytest.fail(
            f"{message} | status={res.status_code}, body={res.text}"
        )


# ======================================================
# 409 Conflict
# ======================================================

class TestNetwork409:
    def test_patch_deleted_public_ip(self, api_client):
        # ER-409-09
        deleted_ip_id = os.getenv("DELETED_PUBLIC_IP_ID")
        assert deleted_ip_id

        res = api_client.patch(
            public_ip_url(deleted_ip_id),
            json=detach_public_ip_payload(),
        )

        body = parse_json_or_fail(res, "409 deleted public ip")
        assert res.status_code == 409
        assert body.get("code") == "unexpected_status"

    def test_delete_deleted_public_ip(self, api_client):
        # ER-409-10
        deleted_ip_id = os.getenv("DELETED_PUBLIC_IP_ID")
        assert deleted_ip_id

        res = api_client.delete(public_ip_url(deleted_ip_id))
        body = parse_json_or_fail(res, "409 deleted public ip")

        assert res.status_code == 409
        assert body.get("code") == "unexpected_status"

    def test_delete_attached_public_ip(self, api_client):
        # ER-409-11 (NIC attached)
        attached_ip_id = os.getenv("ATTACHED_PUBLIC_IP_ID")
        assert attached_ip_id

        res = api_client.delete(public_ip_url(attached_ip_id))
        body = parse_json_or_fail(res, "409 attached public ip")

        # 실제 서버 동작 기준
        assert res.status_code == 409
        assert body.get("code") == "unexpected_status"


# ======================================================
# 422 Unprocessable Entity
# ======================================================

class TestNetwork422:
    @pytest.mark.parametrize(
        "payload, expected_code",
        INVALID_FIREWALL_RULE_CASES,
    )
    def test_patch_virtual_network_invalid_firewall(
        self, api_client, payload, expected_code
    ):
        # ER-422-09, ER-422-10
        res = api_client.patch(
            virtual_network_url(),
            json=payload,
        )

        body = parse_json_or_fail(res, "422 firewall invalid payload")
        assert res.status_code == 422
        assert body.get("code") == expected_code

    @pytest.mark.parametrize(
        "payload, expected_code",
        INVALID_PUBLIC_IP_CASES,
    )
    def test_post_public_ip_invalid_payload(
        self, api_client, payload, expected_code
    ):
        # ER-422-11, ER-422-12
        if isinstance(payload, str):
            res = api_client.post(
                public_ip_url(),
                data=payload,
                headers={"Content-Type": "application/json"},
            )
        else:
            res = api_client.post(
                public_ip_url(),
                json=payload,
            )

        body = parse_json_or_fail(res, "422 public ip invalid payload")
        assert res.status_code == 422
        assert body.get("code") == expected_code
