from clients.digitathya_client import DigitathyaClient


class AuthEndpoints:
    def __init__(self, client=None):
        self.client = client or DigitathyaClient()

    def login(self, payload, headers=None):
        return self.client.post("/login", json=payload, headers=headers)

    # def verify_otp(self, payload, headers=None):
    #     return self.client.post("/verify-otp", json=payload, headers=headers)
    #
    # def resend_otp(self, payload, headers=None):
    #     return self.client.post("/resend-otp", json=payload, headers=headers)

    def refresh_token(self, headers=None):
        return self.client.post("/refresh-token", headers=headers)

    def logout(self, headers=None):
        return self.client.post("/logout", headers=headers)

