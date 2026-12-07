from clients.digitathya_client import DigitathyaClient


class MiscEndpoints:
    def __init__(self, client=None):
        self.client = client or DigitathyaClient()


    def faq_details(self, payload, headers=None):
        return self.client.post("/faq-details", json=payload, headers=headers)

    def upload_file(self, data=None, headers=None, files=None):
        return self.client.post("/upload-file", data=data, headers=headers, files=files)

    def deletion_request(self, payload, headers=None):
        return self.client.post("/deletion_request", json=payload, headers=headers)

    def deletion_request_status(self, headers=None):
        return self.client.post("/deletion_request_status", headers=headers)

    def deletion_request_cancel(self, headers=None):
        return self.client.post("/deletion_request_cancel", headers=headers)

    def app_attest_challenge(self):
        return self.client.get("/app-attest/challenge")
