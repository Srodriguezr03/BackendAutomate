from .base_service import BaseService
from utils.config import BASE_URL, LLAVE_PRIVADA,IDEMPOTENCY_KEY


class UserService(BaseService):

    def __init__(self,token):
        headers = {
            "Private-Merchant-Id": f"{LLAVE_PRIVADA}",
            "Idempotency-Key": f"{IDEMPOTENCY_KEY}"
        }
        super().__init__(BASE_URL, headers)
        self.token = token

    def create_trans(self):
        payload = {
            "token": self.token,
            "amount": {
                "currency": "MXN",
                "subtotalIva": 0,
                "subtotalIva0": 15,
                "iva": 0,
                "ice": 0,
                "extraTaxes": {
                    "iac": 0,
                    "tasaAeroportuaria": 0,
                    "agenciaDeViaje": 0
                }
            },
            "fullResponse": True
        }
        return self.post("/card/v1/charges", json=payload)

    def anulate_trans(self, ticketNumber):
        payload = {
            "fullResponse": False
        }
        return self.post(f"/v1/charges/{ticketNumber}", json=payload)
