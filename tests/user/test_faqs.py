
import pytest
import json


@pytest.mark.user
def test_faqs(authenticated_client, user_api):

    # Get the authenticated user
    auth = authenticated_client

    # Prepare authentication headers
    headers = {}
    headers.update(auth.bearer_headers())
    headers.update(auth.device_headers())

    # Send the FAQs API request
    response = user_api.faqs(headers=headers)

    # Display request and response details
    print("\nActual Request URL:", response.url)
    print("\nStatus Code:", response.status_code)
    print("\nResponse Body:")
    print(json.dumps(response.json(), indent=4))

    # Validate HTTP status code
    assert response.status_code == 200

    # Convert JSON response into Python dictionary
    response_data = response.json()

    # Validate response fields
    assert response_data["status"] == "success"
    assert response_data["status_code"] == 200
    assert response_data["message"] == "FAQs retrieved successfully!"

    # Validate FAQ data
    assert isinstance(response_data["data"], list)
    assert len(response_data["data"]) > 0

    # Validate every FAQ category
    for faq in response_data["data"]:
        assert "id" in faq
        assert "faq_question_title" in faq
