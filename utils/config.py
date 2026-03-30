import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL")
LLAVE_PUBLICA = os.getenv("LLAVE_PUBLICA")
LLAVE_PRIVADA = os.getenv("LLAVE_PRIVADA")
IDEMPOTENCY_KEY = os.getenv("IDEMPOTENCY_KEY")
