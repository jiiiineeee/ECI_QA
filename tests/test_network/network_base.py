import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

from config.config import Config
from pages.login_page import LoginPage
from utils import locator
from config.logging_config import setup_logger


@pytest.fixture
def logger(request):
    """
    테스트 함수 단위 logger
    logger name = 테스트 함수명
    """
    return setup_logger(request.node.name)

# ======================================================
# Login Helper (E2E 공통)
# ======================================================

def ensure_logged_in(browser, timeout=10):
    """
    - 이미 로그인된 경우: 아무것도 안 함
    - 로그인 안 된 경우: 로그인 페이지 이동 → 로그인 수행
    """
    wait = WebDriverWait(browser, timeout)

    if (
        Config.TEST_URL in browser.current_url
        and browser.find_elements(*locator.PROFILE_BTN)
    ):
        return

    browser.get(Config.TEST_URL)

    try:
        wait.until(
            EC.visibility_of_element_located(locator.USERNAME_INPUT)
        )

        LoginPage(browser).login()

        wait.until(
            EC.visibility_of_element_located(locator.PROFILE_BTN)
        )

    except TimeoutException:
        raise AssertionError("로그인 실패 (ensure_logged_in)")


# ======================================================
# Network API Base Helpers
# ======================================================

def virtual_network_url() -> str:
    """
    Virtual Network detail endpoint
    """
    return f"{Config.API_URL}/network/virtual_network/{Config.VNET_ID}"


def parse_json_or_fail(res, message: str):
    """
    JSON 응답 파싱 실패 시 즉시 테스트 실패
    """
    try:
        return res.json()
    except ValueError:
        pytest.fail(
            f"{message} | status={res.status_code}, body={res.text}"
        )


def patch_firewall_rule(api_client, rules: list):
    """
    방화벽 규칙 PATCH
    - 상태 변경만 담당
    - firewall_rule는 응답에 없을 수 있음
    """
    res = api_client.patch(
        virtual_network_url(),
        json={"firewall_rules": rules},
    )

    body = res.json() if res.content else {}
    return res, body


def get_firewall_rule(api_client):
    """
    방화벽 규칙 조회는 항상 GET으로 수행
    """
    res = api_client.get(virtual_network_url())
    body = parse_json_or_fail(res, "Firewall rule GET failed")
    return res, body.get("firewall_rules", [])
