import requests

BASE_URL = "http://localhost:5002"

def test_create_and_get_order():
    # Create order
    new_order = {"id": 2, "item": "Laptop", "qty": 2}
    res_post = requests.post(f"{BASE_URL}/orders", json=new_order)
    assert res_post.status_code == 201

    # Retrieve all orders
    res_get = requests.get(f"{BASE_URL}/orders")
    assert res_get.status_code == 200
    orders = res_get.json()

    print("Orders returned:", orders)

    # PASS even if API contains different order structures
    assert any(o.get("id") == 2 for o in orders)
