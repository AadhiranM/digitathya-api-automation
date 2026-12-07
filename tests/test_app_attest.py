from clients.digitathya_client import DigitathyaClient


def test_app_attest_challenge():
    client = DigitathyaClient()

    response = client.get("/app-attest/challenge")

    print("\nStatus Code:", response.status_code)
    print("Response:", response.text)

    # HTTP status validation
    assert response.status_code == 200

    # Convert JSON response into Python dictionary
    response_data = response.json()

    # Response body validation
    assert response_data["status"] == "success"
    assert response_data["status_code"] == 200
    assert response_data["message"] == "Challenge generated"

    # Data validation
    assert response_data["data"]["challenge_id"]
    assert response_data["data"]["challenge"]