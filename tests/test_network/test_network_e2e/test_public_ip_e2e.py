import pytest
from config.config import Config
from pages.public_ip_page import PublicIPPage
from tests.test_network.network_base import ensure_logged_in
from utils.logger import Log


class TestPublicIPE2E:

    @pytest.fixture(scope="class")
    def session_state(self):
        """
        테스트 간 공유 상태
        """
        return {}

    @pytest.fixture(autouse=True)
    def setup(self, browser):
        self.browser = browser

        # 로그인 보장
        ensure_logged_in(self.browser)

        # 공인 IP 리스트 이동
        self.browser.get(f"{Config.TEST_URL}/network/public-ip")
        self.page = PublicIPPage(self.browser)
        self.page.wait_page_loaded()

    # ======================
    # NET-IP-E2E-01 생성
    # ======================
    def test_add_public_ip(self, session_state):
        created_ip = self.page.create_public_ip_and_get_new_ip()
        assert created_ip

        session_state["public_ip"] = created_ip

    # ======================
    # NET-IP-E2E-02 조회
    # ======================
    def test_get_public_ip(self, session_state):
        ip = session_state.get("public_ip")
        assert ip

        # 리스트에 존재하는지만 확인
        self.page.open_public_ip_by_ip(ip)

    # ======================
    # NET-IP-E2E-03 수정
    # (NIC 연결 → 해제)
    # ======================
    def test_modify_public_ip(self, session_state):
        ip = session_state.get("public_ip")
        assert ip

        # 상세 진입
        self.page.open_public_ip_by_ip(ip)

        # NIC 연결
        self.page.attach_network_interface()

        # 이미 상세 화면이므로 다시 찾지 말고 바로 수정
        self.page.detach_network_interface()

    # ======================
    # NET-IP-E2E-04 삭제
    # ======================
    def test_delete_public_ip(self, session_state):
        ip = session_state.get("public_ip")
        assert ip

        self.page.open_public_ip_by_ip(ip)
        self.page.delete_public_ip()
