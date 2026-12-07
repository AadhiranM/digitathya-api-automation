
import pytest
import json

from payloads.misc_payloads import faq_details_payload


@pytest.mark.misc
def test_faq_details(authenticated_client, misc_api):

    # Step 1: Get authentication details
    auth = authenticated_client

    # Step 2: Prepare headers
    headers = {}
    headers.update(auth.bearer_headers())
    headers.update(auth.device_headers())

    # Step 3: Prepare request payload
    payload = faq_details_payload(1)

    # Step 4: Send API request
    response = misc_api.faq_details(
        payload=payload,
        headers=headers
    )

    # Step 5: Print request and response details
    print("\nRequest URL:", response.url)
    print("\nStatus Code:", response.status_code)
    print("\nResponse Body:")
    print(json.dumps(response.json(), indent=4))

    # Step 6: Validate HTTP status code
    assert response.status_code == 200

    # Step 7: Read response body
    response_data = response.json()

    # Add response body assertions after checking
    # the actual Postman response.
