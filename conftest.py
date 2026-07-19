import pytest
from clients.auth_client import AuthClient
from clients.article_client import ArticleClient
from clients.article_client import ArticleClient
from utils.data_generator import generate_unique_email, generate_unique_username


@pytest.fixture
def auth_client():
    return AuthClient()

@pytest.fixture
def auth_token():
    client = AuthClient()
    username = generate_unique_username()
    email = generate_unique_email()
    password = "Test123"
    response = client.register(username,email,password)
    print(response.status_code)
    print(response.json())
    return response.json()["user"]["token"]

    return response.json()["user"]["token"]


@pytest.fixture
def authenticated_client(auth_token):
    client = AuthClient()
    client.set_token(auth_token)
    return client

@pytest.fixture
def article_client(auth_token):
    client = ArticleClient()
    client.set_token(auth_token)
    return client



    


