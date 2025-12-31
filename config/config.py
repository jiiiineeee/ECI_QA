# config/config.py
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # =====================
    # auth
    # =====================
    TEST_ID = os.getenv("test_id")
    TEST_PW = os.getenv("test_pw")

    # =====================
    # urls (official)
    # =====================
    BASE_URL = os.getenv("BASE_URL")        # portal
    LOGIN_URL = os.getenv("LOGIN_URL")      # login entry

    API_URL = f"{BASE_URL}/api/user/resource"

    # =====================
    # network
    # =====================
    VNET_ID = os.getenv("VNET_ID")
    ZONE_ID = os.getenv("ZONE_ID")

    assert VNET_ID, "VNET_ID 누락 (.env 확인)"
    assert ZONE_ID, "ZONE_ID 누락 (.env 확인)"
