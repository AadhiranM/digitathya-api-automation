from config.settings import API_BASE_URL
from core.api_client import APIClient


class DigitathyaClient(APIClient):
    """Application-level client. Endpoint classes can extend/use this client."""

    def __init__(self):
        super().__init__(API_BASE_URL)
