# --- 버킷 생성 ---
def get_bucket_create_payload(name, size=10):
    return {
        "name": name,
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "size_gib": size,
        "tags": {}
    }

# --- 버킷 사이즈 수정 ---
def get_bucket_update_payload(size=20):
    return {"size_gib": size}

# --- 사용자 생성 ---
def get_user_create_payload(name, zone_id="0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0"):
    return {
        "zone_id": zone_id,
        "name": name,
        "tags": {}
    }

# --- 사용자 이름 수정 ---
def get_user_patch_payload(new_name):
    return {"name": new_name}

# --- 사용자 권한 생성 ---
def get_user_grant_payload(bucket_id, user_id, permission="read_write", zone_id="0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0"):
    return {
        "object_storage_id": bucket_id,
        "object_storage_user_id": user_id,
        "permission": permission,
        "zone_id": zone_id
    }

PATCH_READ_ONLY = {"permission": "read_only"}

# --- 권한 수정 ---
def get_grant_patch_payload(permission="read_only"):
    return {"permission": permission}
