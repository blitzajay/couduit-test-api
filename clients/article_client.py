from clients.base_client import BaseClient


class ArticleClient(BaseClient):
    def create_article(self, title, description, body, tagList):
        payload = {
                        "article": {
                            "title": title,
                            "description": description,
                            "body": body,
                            "tagList": tagList
                        }
                        }
        
        return self.post("/articles", json=payload)
        
