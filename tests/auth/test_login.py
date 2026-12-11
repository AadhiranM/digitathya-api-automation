
import pytest

from clients.digitathya_client import DigitathyaClient
from config import settings
from endpoints.auth_endpoints import AuthEndpoints
from payloads.auth_payloads import login_payload


@pytest.mark.smoke
@pytest.mark.auth
def test_login():
    # Step 1: Create API client and authentication endpoint
    client = DigitathyaClient()
    auth = AuthEndpoints(client)

    # Step 2: Prepare login request payload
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

    # Step 3: Send login API request
    response = auth.login(payload)

    # Step 4: Print API response details
    print("\nStatus Code:", response.status_code)
    print("Response:", response.text)

    # Step 5: Validate HTTP status code
    assert response.status_code == 200, (
        f"Expected status code 200, but received {response.status_code}. "
        f"Response: {response.text}"
    )

    # Step 6: Convert JSON response into Python dictionary
    response_data = response.json()

    # Step 7: Validate response is a dictionary
    assert isinstance(response_data, dict), (
        f"Expected API response to be a dictionary. "
        f"Received: {type(response_data).__name__}. "
        f"Response: {response_data}"
    )

    # Step 8: Validate login status
    assert response_data.get("status") == "success", (
        f"Login status was not successful. Response: {response_data}"
    )

    # Step 9: Validate data object exists and is a dictionary
    assert isinstance(response_data.get("data"), dict), (
        f"Login response is missing a valid 'data' object. "
        f"Response: {response_data}"
    )

    # Step 10: Validate access token
    assert response_data["data"].get("access_token"), (
        "Access token is missing from the login response"
    )
