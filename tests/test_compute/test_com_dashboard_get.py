import pytest

class TestComputeDashboard:
    def test_get_com_dashboard(self, api_client):
        vm_endpoint = f"{api_client.base_url}/compute/virtual_machine"

        res = api_client.get(vm_endpoint)
        assert res.status_code == 200

        try:
            vms = res.json()
        except ValueError:
            pytest.fail("Response body is not valid JSON")
        total = len(vms)
        
        assert isinstance(vms, list)

        active = 0
        wait = 0
        process = 0

        for vm in vms:
            status = vm.get("status")
            if status == "deleted":
                continue
            elif status == "idle":
                active += 1
            elif status in ["allocated", "prepared"]:
                wait += 1
            elif status in ["started", "terminating"]:
                process += 1
            else:
                pytest.fail(f"Unknown VM status: {status}")

        assert active + wait + process == total
    
            