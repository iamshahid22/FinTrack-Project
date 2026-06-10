def register_user_service(user):

    return {
        "message": "User registered successfully",
        "name": user.name,
        "email": user.email
    }