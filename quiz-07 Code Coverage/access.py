def check_access(user_role, is_Active):
    access = "denied"
    if user_role == "admin" and is_Active:
        access = "granted"
    return access