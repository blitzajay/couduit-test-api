import uuid

def generate_unique_username():
    return f"user_{uuid.uuid4().hex[:8]}"

def generate_unique_email():
    return f"{uuid.uuid4().hex[:8]}@test.com"


