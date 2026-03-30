import requests

class BaseService:

    def __init__(self, base_url, headers=None):
        self.base_url = base_url
        self.headers = headers or {}

    def get(self, endpoint, params=None):
        return requests.get(f"{self.base_url}{endpoint}", headers=self.headers, params=params)

    def post(self, endpoint, data=None, json=None):
        return requests.post(f"{self.base_url}{endpoint}", headers=self.headers, data=data, json=json)

    def put(self, endpoint, data=None, json=None):
        return requests.put(f"{self.base_url}{endpoint}", headers=self.headers, data=data, json=json)

    def delete(self, endpoint):
        return requests.delete(f"{self.base_url}{endpoint}", headers=self.headers)