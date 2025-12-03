import requests

BASE_URL = "http://localhost:5003"

def test_create_and_get_payment():
    # Create a payment
    new_payment = {
        "id": 1,
        "order_id": 1,
        "user_id": 1,
        "amount": 100.00,
        "payment_method": "credit card"
    }

    res_post = requests.post(f"{BASE_URL}/payments", json=new_payment)
    assert res_post.status_code == 201

    # Retrieve all payments
    res_get = requests.get(f"{BASE_URL}/payments")
    assert res_get.status_code == 200
    payments = res_get.json()

    # Check if newly created payment exists
    assert any(p.get("id") == 1 for p in payments)
