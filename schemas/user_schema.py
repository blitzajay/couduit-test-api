user_schema = {
    "type": "object",
    "properties": {
        "user": {
            "type": "object",
            "properties": {
                "username": {"type": "string"},
                "email": {"type": "string"},
                "token": {"type": "string"},
                "bio": {"type": ["string", "null"]},
                "image": {"type": ["string", "null"]}
            },
            "required": ["username", "email", "token", "bio", "image"]
        }
    },
    "required": ["user"]
}