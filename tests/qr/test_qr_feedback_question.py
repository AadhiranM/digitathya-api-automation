import pytest
import json
from payloads.qr_payloads import qr_feedback_question_payload

@pytest.mark.qr
def test_qr_feedback_question(authenticated_client, qr_api):

    auth = authenticated_client

    headers = {}
    headers.update(auth.bearer_headers())
    headers.update(auth.device_headers())

    payload = qr_feedback_question_payload()

    response = qr_api.feedback_question(payload=payload,headers=headers)

    print("Complete Response Body:")
    print(json.dumps(response.json(), indent=4))
    print("\nStatus Code:", response.status_code)
    print("Response:", response.text)

    assert response.status_code == 200

    response_data = response.json()

    assert response_data["status"] == "success"
    assert response_data["status_code"] == 200
    assert isinstance(response_data["data"], list)

    if response_data["data"]:
        question = response_data["data"][0]

        assert "id" in question
        assert "question" in question
        assert "question_type" in question