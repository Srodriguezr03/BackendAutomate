import pytest

from services.auth_service import AuthService
from utils.report_manager import init_report


def pytest_sessionstart(session):
    init_report()
@pytest.fixture(scope="session")
def auth_token():
    auth_service = AuthService()
    response = auth_service.login()

    assert response.status_code == 201

    token = response.json().get("token")
    return token