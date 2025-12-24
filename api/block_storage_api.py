import requests


class ApiClientWithCookies:
    def __init__(self, driver):
        self.driver = driver
        self.session = requests.Session()

    def sync_cookies_from_browser(self):
        """
        Selenium 브라우저 쿠키 → requests 세션으로 복사
        """
        for c in self.driver.get_cookies():
            self.session.cookies.set(
                name=c["name"],
                value=c["value"],
                domain=c.get("domain"),
                path=c.get("path", "/")
            )

    def set_auth_header(self, token):
        self.session.headers.update({
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "Accept": "*/*",
            "User-Agent": "python-requests"
        })

    def post(self, url, json=None):
        return self.session.post(url, json=json)

    def get(self, url):
        return self.session.get(url)