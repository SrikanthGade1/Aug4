from core.request_context import get_request_context
from utils.user_helpers import get_users, create_user, delete_user

def test_get_users(config):
    playwright, context = get_request_context(config["base_url"], config["headers"])
    response = get_users(context)
    assert response.status == 200
    print("Status:", response.status)
    print("Body:", response.json())
    playwright.stop()

def test_create_user(config):
    playwright, context = get_request_context(config["base_url"], config["headers"])
    response = create_user(context, "Srikanth", "Engineer")
    assert response.status == 201
    print("Status:", response.status)
    print("Body:", response.json())
    playwright.stop()

def test_delete_user(config):
    playwright, context = get_request_context(config["base_url"], config["headers"])
    response = delete_user(context, 2)  # example user_id
    assert response.status in [200, 204]
    print("Status:", response.status)
    playwright.stop()
