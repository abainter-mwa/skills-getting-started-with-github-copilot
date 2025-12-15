import pytest
from fastapi.testclient import TestClient
from src.app import app

client = TestClient(app)

def test_root_redirect():
    response = client.get("/")
    assert response.status_code == 200 or response.status_code == 307

def test_get_activities():
    response = client.get("/activities")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)
    assert "Soccer Team" in data

def test_signup_and_unregister():
    # Use a unique email for testing
    activity = "Soccer Team"
    email = "pytestuser@mergington.edu"
    # Signup
    signup = client.post(f"/activities/{activity}/signup?email={email}")
    assert signup.status_code == 200 or signup.status_code == 400  # 400 if already signed up
    # Unregister
    unregister = client.post(f"/activities/{activity}/unregister", json={"email": email})
    assert unregister.status_code == 200 or unregister.status_code == 404
    # Unregister again should 404
    unregister2 = client.post(f"/activities/{activity}/unregister", json={"email": email})
    assert unregister2.status_code == 404

def test_signup_duplicate():
    activity = "Basketball Club"
    email = "pytestdupe@mergington.edu"
    # Signup first time
    client.post(f"/activities/{activity}/unregister", json={"email": email})
    signup1 = client.post(f"/activities/{activity}/signup?email={email}")
    assert signup1.status_code == 200
    # Signup again should fail
    signup2 = client.post(f"/activities/{activity}/signup?email={email}")
    assert signup2.status_code == 400
    # Cleanup
