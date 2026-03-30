from .base_service import BaseService
from utils.config import BASE_URL, LLAVE_PUBLICA


class AuthService(BaseService):

    def __init__(self):
        headers = {
            "Public-Merchant-Id": LLAVE_PUBLICA,
            "Content-Type": "application/json"
        }
        super().__init__(BASE_URL, headers)

    def login(self):
        payload = {
            "card": {
                "name": "John Doe",
                "number": "5451951574925480",
                "expiryMonth": "08",
                "expiryYear": "28",
                "cvv": "121"
            },
            "totalAmount": 15,
            "currency": "MXN"
        }
        response = self.post("/card/v1/tokens", json=payload)
        return response
