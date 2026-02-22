def validate_users(users):
    validated = []

    for user in users:
        if (
            "id" in user and
            "name" in user and
            "email" in user and
            "@" in user["email"]
        ):
            validated.append({
                "id": user["id"],
                "name": user["name"],
                "email": user["email"]
            })

    return validated