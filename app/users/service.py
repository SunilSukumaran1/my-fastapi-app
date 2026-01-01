# app/users/services.py

def get_user_details(username: str):
    # Simulate database fetch
    return {
        "username": username,
        "email": f"{username}@example.com",
        "role": "user"
    }
