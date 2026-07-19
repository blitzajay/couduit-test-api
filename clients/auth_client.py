from clients.base_client import BaseClient

class AuthClient(BaseClient):

    def register(self, username, email, password):
        payload = {
            "user": {
                "username": username,
                "email": email,
                "password": password
            }
        }

        return self.post("/users", json=payload)
    
    def login(self, email, password):
        payload = {
            "user": {
                "email": email,
                "password": password
                }
        }

        return self.post("/users/login", json=payload)

