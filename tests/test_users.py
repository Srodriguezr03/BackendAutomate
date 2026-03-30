from services.user_service import UserService
from utils.report_manager import log_transaction


def test_create(auth_token):
    user_service = UserService(auth_token)

    response = user_service.create_trans()

    ticket = None
    try:
        ticket = response.json().get("ticketNumber")
    except:
        pass

    if response.status_code == 201:
        log_transaction("test_create", "SUCCESS", ticket, response)
    else:
        log_transaction("test_create", "FAILED", ticket, response)

    assert response.status_code == 201


def test_delete(auth_token):
    user_service = UserService(auth_token)

    create_response = user_service.create_trans()
    ticket = create_response.json().get("ticketNumber")

    anular_response = user_service.anulate_trans(ticket)

    if anular_response.status_code == 201:
        log_transaction("test_delete", "SUCCESS", ticket, anular_response)
    else:
        log_transaction("test_delete", "FAILED", ticket, anular_response)

    assert anular_response.status_code == 201
