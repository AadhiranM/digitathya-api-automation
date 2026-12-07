import requests
from config.settings import REQUEST_TIMEOUT, VERIFY_SSL


class APIClient:
    """Common HTTP client used by all API endpoint classes."""

    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()

    def request(self, method, endpoint, *, headers=None, params=None,
                json=None, data=None, files=None, timeout=None):
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        return self.session.request(
            method=method,
            url=url,
            headers=headers,
            params=params,
            json=json,
            data=data,
            files=files,
            timeout=timeout or REQUEST_TIMEOUT,
            verify=VERIFY_SSL,
        )

    def get(self, endpoint, **kwargs):
        return self.request("GET", endpoint, **kwargs)

    def post(self, endpoint, **kwargs):
        return self.request("POST", endpoint, **kwargs)

    def put(self, endpoint, **kwargs):
        return self.request("PUT", endpoint, **kwargs)

    def patch(self, endpoint, **kwargs):
        return self.request("PATCH", endpoint, **kwargs)

    def delete(self, endpoint, **kwargs):
        return self.request("DELETE", endpoint, **kwargs)
