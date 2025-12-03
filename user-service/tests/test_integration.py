import requests

BASE_URL = "http://localhost:5000"

def test_get_users():
    res = requests.get(f"{BASE_URL}/users")
    assert res.status_code == 200
    
    users = res.json()
    assert isinstance(users, list)
    assert len(users) >= 1

    # Validate keys without KeyError
    user = users[0]
    assert "email" in user
    assert "name" in user
    assert "payment" in user
