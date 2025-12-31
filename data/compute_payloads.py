# data/compute_payloads.py

def compute_vm_payload(name="team1-vm"):
    return {
        "name": name,
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "instance_type_id": "4c08f395-0679-4abc-a38d-ca108c0e1a42",
        "always_on": False,
        "dr": False,
        "username": "gooreumi",
        "password": "VMcreateteam1",
        "on_init_script": ""
    }

def compute_vc_payload(name="team1-vc"):
    return{
        "name":name,
        "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "instance_type_id":"ebd06725-a089-4cf8-a0d1-cc7f50b94d17"
    }
def compute_patch_name(name):
    return{
        "name":name
    }
def compute_error_422_payload():
    return {
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "instance_type_id": "4c08f395-0679-4abc-a38d-ca108c0e1a42"
    }
