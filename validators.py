def validate_webhook(data):
    if not data:
        return False, "No data received"

    if "name" not in data:
        return False, "Missing 'name' field"

    if "message" not in data:
        return False, "Missing 'message' field"

    return True, "Valid data"