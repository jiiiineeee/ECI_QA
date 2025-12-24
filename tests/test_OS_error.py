import pytest

class TestAuthExpiredToken:
    def test_request_with_expired_token(self, api_client):
    
        endpoint = f"{api_client.base_url}/storage/object_storage"
        
        # 기존 정상 토큰 백업
        original_auth = api_client.headers.get("Authorization")

        # 만료된 가짜 토큰
        expired_token = (
            "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9."
            "eyJleHAiOjE1MTYyMzkwMjIsIm5hbWUiOiJKb2huIERvZSIsImlhdCI6MTUxNjIzOTAyMn0."
            "SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c"
        )

        try:
            api_client.headers.update({"Authorization": f"Bearer {expired_token}"})

            response = api_client.get(endpoint)

            # 403 Unauthorized가 오면 성공
            if response.status_code == 403:
                print(f"\n403 응답을 확인했습니다.")
            elif response.status_code == 200:
                pytest.fail("만료된 토큰으로 접근했는데 200 OK가 반환되었습니다.")
            else:
                pytest.fail(f"예상치 못한 응답 코드: {response.status_code} (내용: {response.text})")

        finally:
            # 헤더 복구
            api_client.headers.update({"Authorization": original_auth})