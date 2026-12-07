import os
from pathlib import Path

from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parents[1]
load_dotenv(ROOT_DIR / ".env")

BASE_URL = os.getenv("BASE_URL", "").rstrip("/")
API_VERSION = os.getenv("API_VERSION", "v1")
REQUEST_TIMEOUT = int(os.getenv("REQUEST_TIMEOUT", "30"))
VERIFY_SSL = os.getenv("VERIFY_SSL", "true").lower() == "true"

API_BASE_URL = f"{BASE_URL}/api/{API_VERSION}" if BASE_URL else ""
LOGIN_APP_VERSION = os.getenv("LOGIN_APP_VERSION")
LOGIN_DEVICE_NAME = os.getenv("LOGIN_DEVICE_NAME")
LOGIN_DEVICE_TOKEN = os.getenv("LOGIN_DEVICE_TOKEN")
LOGIN_MOBILE = os.getenv("LOGIN_MOBILE")
LOGIN_MOBILE_PREFIX = os.getenv("LOGIN_MOBILE_PREFIX")
LOGIN_OS_TYPE = os.getenv("LOGIN_OS_TYPE")
LOGIN_OS_VERSION = os.getenv("LOGIN_OS_VERSION")
LOGIN_DEVICE_TYPE = os.getenv("LOGIN_DEVICE_TYPE")
LOGIN_USER_UID = os.getenv("LOGIN_USER_UID")