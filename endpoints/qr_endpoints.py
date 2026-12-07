from clients.digitathya_client import DigitathyaClient


class QREndpoints:
    def __init__(self, client=None):
        self.client = client or DigitathyaClient()

    def verification(self, data, headers=None, files=None):
        return self.client.post(
            "/user/qr-code-verification",
            data=data,
            headers=headers,
            files=files,
        )

    def feedback_question(self, payload, headers=None):
        return self.client.post(
            "/user/qr-feedback-question",
            json=payload,
            headers=headers
        )

    def feedback_submit(self, data, headers=None, files=None):
        return self.client.post(
            "/user/qr-feedback-submit",
            data=data,
            headers=headers,
            files=files,
        )

    def not_scannable_feedback(self, data, headers=None, files=None):
        return self.client.post(
            "/user/qr-not-scannable-feedback",
            data=data,
            headers=headers,
            files=files,
        )

    def scan_history(self, payload, headers=None):
        return self.client.post("/scan-history", json=payload, headers=headers)

    def scan_history_details(self, payload, headers=None):
        return self.client.post("/scan-history-details", json=payload, headers=headers)

    def fake_product_details(self, payload, headers=None):
        return self.client.post("/fake-product-details", json=payload, headers=headers)

    def scan_history_tabs(self, headers=None):
        return self.client.post("/scan-history-tabs", headers=headers)
