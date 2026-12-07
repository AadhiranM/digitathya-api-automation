class AuthManager:
    """Holds runtime authentication state for the current test session."""

    def __init__(self):
        self.access_token = None
        self.refresh_token = None
        self.device_token = None


    def set_access_token(self, token):
        self.access_token = token

    def set_refresh_token(self, token):
        self.refresh_token = token

    def set_device_token(self, token):
        self.device_token = token

    def bearer_headers(self):
        if not self.access_token:
            raise RuntimeError("Access token is not available.")
        return {"Authorization": f"Bearer {self.access_token}"}

    def device_headers(self):
        if not self.device_token:
            raise RuntimeError("Device token is not available.")
        return {"Device-Token": self.device_token}
