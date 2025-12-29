load_dotenv()

BASE_URL = os.getenv("BASE_URL")
VNET_ID = os.getenv("VNET_ID")
ZONE_ID = os.getenv("ZONE_ID")

assert BASE_URL, "BASE_URL 누락 (.env 확인)"
assert VNET_ID, "VNET_ID 누락 (.env 확인)"
assert ZONE_ID, "ZONE_ID 누락 (.env 확인)"

BASE_API_URL = f"{BASE_URL}/api/user/resource"


# ======================================================
# helpers
# ======================================================

def virtual_network_url():
    return f"{BASE_API_URL}/network/virtual_network/{VNET_ID}"


def public_ip_url(public_ip_id=None):
    base = f"{BASE_API_URL}/network/public_ip"
    return f"{base}/{public_ip_id}" if public_ip_id else base


def parse_json_or_fail(res, message):
    try:
        return res.json()
    except ValueError:
        pytest.fail(
            f"{message} | status={res.status_code}, body={res.text}"
        )


def patch_firewall_rules(api_client, rules):
    res = api_client.patch(
        virtual_network_url(),
        json={"firewall_rules": rules},
    )
    body = parse_json_or_fail(
        res, "Firewall rule response is not valid JSON"
    )
    return res, body


# ======================================================
# firewall rule tests
# ======================================================

class TestNetFR:
    def test_add_firewall_rule(self, api_client):
        # NET-FR-01 방화벽 규칙 추가 (TCP)
        rule = allow_all_rule()
        rule["proto"] = "TCP"

        res, body = patch_firewall_rules(api_client, [rule])

        assert res.status_code == 200
        assert body.get("id")

    def test_get_firewall_rules(self, api_client):
        # NET-FR-02 방화벽 규칙 조회
        res = api_client.get(virtual_network_url())
        body = parse_json_or_fail(
            res, "Firewall rule get response is not valid JSON"
        )

        assert res.status_code == 200
        rules = body.get("firewall_rules")
        assert isinstance(rules, list)

    def test_modify_firewall_rule(self, api_client):
        # NET-FR-03 방화벽 규칙 수정 (UDP)
        rule = allow_all_rule()
        rule["proto"] = "UDP"

        res, body = patch_firewall_rules(api_client, [rule])

        assert res.status_code == 200
        assert body.get("id")

    def test_reorder_firewall_rules(self, api_client):
        # NET-FR-05 방화벽 규칙 순서 변경
        rule_tcp = allow_all_rule()
        rule_tcp["proto"] = "TCP"

        rule_udp = allow_all_rule()
        rule_udp["proto"] = "UDP"

        res, body = patch_firewall_rules(
            api_client,
            [rule_udp, rule_tcp],
        )

        assert res.status_code == 200
        assert body.get("id")

    def test_delete_firewall_rules(self, api_client):
        # NET-FR-04 방화벽 규칙 삭제
        res, body = patch_firewall_rules(api_client, [])

        assert res.status_code == 200
        assert body.get("id")

