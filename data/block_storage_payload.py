def create_block_storage_payload(): 
    return {
        "name": "disk-t1",
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "size_gib": 10,
        "dr": False,
        "image_id": None,
        "snapshot_id": None
    }

def edit_block_storage_payload():
    return {
        "name": "disk-t1-1",
    }

def create_snapshot_payload(block_storage_id):
    return {
        "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "name": "snapshot-t1",
        "block_storage_id": block_storage_id
    }

def edit_snapshot_payload():
    return {
        "name": "snapshot-t1-1",
    }

def create_snapshot_scheduler_payload(block_storage_id):
    return {
        "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "name": "snapshot-scheduler-t1",
        "block_storage_id": block_storage_id,
        "cron_expression":"2 4 * * *",
        "max_snapshots":7
    }

def edit_snapshot_scheduler_payload():
    return {
        "name": "snapshot-scheduler-t1-1",
    }

def create_snapshot_error_payload1():
    return {
        "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "name":"snapshot-11",
        "block_storage_id":"12345678901234567890123456789012"
    }

def create_snapshot_error_payload2():
    return {
        "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "name":"snapshot-11",
        "block_storage_id":"123"
    }

def create_snapshot_scheduler_error_payload1():
        return {
            "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "name":"snapshot-scheduler-t1",
            "block_storage_id": "123e4567-e89b-12d3-a456-426614174000",
            "cron_expression":"2 4 * * *",
            "max_snapshots":7,
            "tags":{}
        }

def create_snapshot_scheduler_error_payload2():
            return {
                "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
                "name":"snapshot-scheduler-t1",
                "block_storage_id":"123"
            }

def create_block_storage_error_payload():
    return {
        "name": "disk-t1",
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad",
        "size_gib": 10,
        "dr": False,
        "image_id": None,
        "snapshot_id": None
    }