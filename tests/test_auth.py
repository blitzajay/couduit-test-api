import pytest

from clients.auth_client import AuthClient
from utils.data_generator import generate_unique_username, generate_unique_email
from validators.schema_validator import validate_schema
from schemas.user_schema import user_schema

def test_register_user(auth_client):
    
    username = generate_unique_username()
    email = generate_unique_email()
    password = "Test@123"

    response = auth_client.register(username, email, password)
    # print("SENT BODY:", response.request.body)
    # print(response.status_code)
    # print(response.json())


    assert response.status_code == 201
    body = response.json()
    assert body["user"]["username"] == username
    assert body["user"]["email"] == email
    assert "token" in body["user"]

@pytest.mark.xfail(reason="Conduit allows duplicate email registration - known bug, see [ticket/notes]")
def test_registering_using_existing_user(auth_client):
    username = "ajay6622"
    email = "ajay6622@gmail.com"
    password = "Test@123"
    response = auth_client.register(username, email, password)
    print(response)
    assert response.status_code == 422, "Expected duplicate email registration to be rejected"

def test_login(auth_client):
    username = "ajay6622"
    email = "ajay6622@gmail.com"
    password = "Test@123"
    response = auth_client.login(email, password)
    response_body = response.json()
    print(response.status_code)
    print(response.json)
    assert response_body["user"]["email"] == email
    assert response_body["user"]["username"] == username
    login_token = response_body["user"]["token"]

def test_register_user(auth_client):
    username = generate_unique_username()
    email = generate_unique_email()
    password = "Test@123"

    response = auth_client.register(username, email, password)

    assert response.status_code == 201
    body = response.json()
    assert body["user"]["username"] == username
    assert body["user"]["email"] == email
    assert "token" in body["user"]

    # new lines go here, at the end of this same test function
    is_valid, error = validate_schema(response.json(), user_schema)
    assert is_valid, error
    




    
