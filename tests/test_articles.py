import pytest
from clients.article_client import ArticleClient

def test_create_article(article_client):
    response = article_client.create_article(
        title="My First Article",
        description="A short description",
        body="This is the body content of the article.",
        tagList=["testing", "python"]
    )

    assert response.status_code == 201