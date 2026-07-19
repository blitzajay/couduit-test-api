import requests
from config.settings import BASE_URL
from urllib3.util.retry import Retry
from requests.adapters import HTTPAdapter

class BaseClient:
    def __init__(self, token = None):
        self.base_url = BASE_URL
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json"})

        retry_strategy = Retry(
            total=3,
            status_forcelist=[502,503,504],
            backoff_factor=1
        )

        adapter = HTTPAdapter(max_retries=retry_strategy)
        self.session.mount("https://", adapter)
        self.session.mount("http://", adapter)


        if token:
            self.set_token(token)

    def set_token(self, token):
        self.session.headers.update({"Authorization": f"Token {token}"})

    def get(self, endpoint, **kwargs):
        return self.session.get(f"{self.base_url}{endpoint}", **kwargs)
    
    def post(self, endpoint, json=None, **kwargs):
        return self.session.post(f"{self.base_url}{endpoint}", json=json, **kwargs)

    def put(self, endpoint, json=None, **kwargs):
        return self.session.put(f"{self.base_url}{endpoint}", json=json, **kwargs)

    def delete(self, endpoint, **kwargs):
        return self.session.delete(f"{self.base_url}{endpoint}", **kwargs)
    


    