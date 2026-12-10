import pytest

from clients.digitathya_client import DigitathyaClient
from config import settings
from endpoints.auth_endpoints import AuthEndpoints
from payloads.auth_payloads import login_payload


@pytest.mark.smoke
@pytest.mark.auth
def test_login():
    client = DigitathyaClient()
    auth = AuthEndpoints(client)

    payload = login_payload(
        app_version=settings.LOGIN_APP_VERSION,
        device_name=settings.LOGIN_DEVICE_NAME,
        device_token=settings.LOGIN_DEVICE_TOKEN,
        mobile=settings.LOGIN_MOBILE,
        mobile_prefix=settings.LOGIN_MOBILE_PREFIX,
        os_type=settings.LOGIN_OS_TYPE,
        os_version=settings.LOGIN_OS_VERSION,
        device_type=settings.LOGIN_DEVICE_TYPE,
        user_uid=settings.LOGIN_USER_UID,
    )

    response = auth.login(payload)

    print("\nStatus Code:", response.status_code)
    print("Response:", response.text)

    assert response.status_code == 200, (
        f"Expected status code 200, but received {response.status_code}. "
        f"Response: {response.text}"
    )

    response_data = response.json()

    assert response_data["status"] == "success", (
        f"Login status was not successful. Response: {response_data}"
    )
    assert response_data["data"]["access_token"], (
        "Access token is missing from the login response"
    )