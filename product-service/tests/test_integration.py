import requests

BASE_URL = "http://localhost:5001"

def test_get_products():
    res = requests.get(f"{BASE_URL}/products")
    assert res.status_code == 200
    
    products = res.json()
    assert isinstance(products, list)
    assert len(products) >= 1

    p = products[0]

    assert "Imeid" in p
    assert "name" in p
    assert "company" in p
    assert "price" in p
