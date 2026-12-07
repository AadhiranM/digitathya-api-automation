from clients.digitathya_client import DigitathyaClient


class UserEndpoints:
    def __init__(self, client=None):
        self.client = client or DigitathyaClient()

    def profile_update(self, data=None, headers=None, files=None):
        return self.client.post("/profile-update", data=data, headers=headers, files=files)

    def home_page_content(self, payload, headers=None):
        return self.client.post("/home-page-content", json=payload, headers=headers)

    def check_user_status(self, payload):
        return self.client.post("/check-user-status", json=payload)

    def user_details(self, headers=None):
        return self.client.post("/user-details", headers=headers)

    def get_help_list(self, headers=None):
        return self.client.post("/get-help-list", headers=headers)

    def faqs(self,headers=None):
        return self.client.post("/faqs",headers=headers)
