import pytest

from clients.digitathya_client import DigitathyaClient
from config import settings
from core.auth import AuthManager
from endpoints.auth_endpoints import AuthEndpoints
from endpoints.user_endpoints import UserEndpoints
from payloads.auth_payloads import login_payload
from endpoints.qr_endpoints import QREndpoints
from endpoints.misc_endpoints import MiscEndpoints

@pytest.fixture(scope="session")
def client():
    return DigitathyaClient()


@pytest.fixture(scope="session")
def auth_manager():
    return AuthManager()

@pytest.fixture(scope="session")
def qr_api(client):
    return QREndpoints(client)

@pytest.fixture(scope="session")
def auth_api(client):
    return AuthEndpoints(client)


@pytest.fixture(scope="session")
def user_api(client):
    return UserEndpoints(client)


@pytest.fixture(scope="session")
def authenticated_client(client, auth_api, auth_manager):

    auth_manager.set_device_token(
        settings.LOGIN_DEVICE_TOKEN
    )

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

    response = auth_api.login(payload)

    assert response.status_code == 200

    response_data = response.json()

    access_token = response_data["data"]["access_token"]

    auth_manager.set_access_token(access_token)

    return auth_manager

@pytest.fixture(scope="session")
def misc_api(client):
    return MiscEndpoints(client)