import pytest
from payloads.user_payloads import profile_update_data


@pytest.mark.user
def test_profile_update(authenticated_client, user_api):

    auth = authenticated_client

    data = profile_update_data(
        email="abcdgffg@yahoo.co.in",
        name="Testing Mobile Team"
    )

    headers = {}

    headers.update(auth.bearer_headers())
    headers.update(auth.device_headers())

    files = {
        "email": (None, data["email"]),
        "name": (None, data["name"])
    }

    response = user_api.profile_update(
        files=files,
        headers=headers
    )

    print("\nStatus Code:", response.status_code)
    print("Response:", response.text)

    assert response.status_code == 200



# import pytest
#
# from payloads.user_payloads import profile_update_data


@pytest.mark.user
def test_profile_update_with_image(authenticated_client, user_api):

    auth = authenticated_client

    data = profile_update_data(
        email="abcdgffg@yahoo.co.in",
        name="Testing Mobile Team"
    )

    # Use the existing profile image URL from your test data.
    profile_picture_url = "https://storage.googleapis.com/digitathya/dev/user/profile/temp/1745400366_f87fa661-7d28-4ebc-8f35-425a27e3f622.jpg"

    headers = {}
    headers.update(auth.bearer_headers())
    headers.update(auth.device_headers())

    files = {
        "profile_picture_url": (None, profile_picture_url),
        "email": (None, data["email"]),
        "name": (None, data["name"])
    }

    response = user_api.profile_update(
        files=files,
        headers=headers
    )

    print("\nStatus Code:", response.status_code)
    print("Response:", response.text)

    assert response.status_code == 200
