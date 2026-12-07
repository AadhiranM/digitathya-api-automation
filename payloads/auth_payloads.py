def login_payload(
    app_version,
    device_name,
    device_token,
    mobile,
    mobile_prefix,
    os_type,
    os_version,
    device_type,
    user_uid,
):
    return {
        "app_version": app_version,
        "device_name": device_name,
        "device_token": device_token,
        "mobile": mobile,
        "mobile_prefix": mobile_prefix,
        "os_type": os_type,
        "os_version": os_version,
        "device_type": device_type,
        "user_uid": user_uid,
    }