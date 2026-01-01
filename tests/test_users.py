from fastapi.testclient import TestClient
from fastapi import FastAPI
import pytest

def create_test_app(monkeypatch):
    # import inside the factory to use current project modules
    from app.users.routes_users import public_router, protected_router
    from app.auth.deps import get_current_user, require_authenticated_user
    from app.users import service

    # create a small test app and include the routers under test
    app = FastAPI()
    app.include_router(public_router)
    app.include_router(protected_router)

    # stub the service used by the route so tests are isolated
    def mock_get_user_details(username):
        return {"username": username, "email": "admin@example.com"}
    
    # Use the full module path for monkeypatch
    monkeypatch.setattr("app.users.service.get_user_details", mock_get_user_details)

    # override auth dependencies so tests don't need real JWTs
    app.dependency_overrides[get_current_user] = lambda: "admin"

    def fake_require_authenticated_user(request=None):
        # set a fake user on request.state if route handlers expect it
        if request is not None:
            request.state.user = "admin"
    app.dependency_overrides[require_authenticated_user] = fake_require_authenticated_user

    return app

def test_get_user_details_success(monkeypatch):
    app = create_test_app(monkeypatch)
    client = TestClient(app)

    resp = client.get("/getUserDetails")
    assert resp.status_code == 200
    body = resp.json()
    assert body["user"]["username"] == "admin"
    assert body["message"] == "Access granted!"

def test_create_user_success(monkeypatch):
    app = create_test_app(monkeypatch)
    client = TestClient(app)

    payload = {"username": "bob", "email": "bob@example.com", "password": "password123"}
    resp = client.post("/createUser", json=payload)
    assert resp.status_code == 200
    assert "User creation endpoint" in resp.json()["message"]

def test_create_user_invalid_email_returns_422(monkeypatch):
    app = create_test_app(monkeypatch)
    client = TestClient(app)

    payload = {"username": "bob", "email": "invalid-email", "password": "password123"}
    resp = client.post("/createUser", json=payload)
    assert resp.status_code == 422
    details = resp.json().get("detail", [])
    # ensure our custom validator error message appears
    assert any("Invalid email format" in err.get("msg", "") for err in details)