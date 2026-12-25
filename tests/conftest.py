import pytest
import app as app_module


@pytest.fixture(autouse=True)
def reset_users():
    """Remet la liste des utilisateurs a zero avant chaque test."""
    app_module.users = [
        {"id": 1, "name": "Noam"},
        {"id": 2, "name": "Dana"},
    ]
    yield


@pytest.fixture
def client():
    app_module.app.config["TESTING"] = True
    return app_module.app.test_client()
