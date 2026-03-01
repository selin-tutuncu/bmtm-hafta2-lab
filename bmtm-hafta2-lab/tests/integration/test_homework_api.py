import pytest

def test_api_absolute_success(client):
    """Absolute endpoint'i doğru çalışma kontrolü."""
    response = client.post("/api/absolute", json={"number": -5})
    assert response.status_code == 200
    assert response.get_json()["result"] == 5

def test_api_factorial_success(client):
    """Factorial endpoint'i doğru çalışma kontrolü."""
    response = client.post("/api/factorial", json={"n": 5})
    assert response.status_code == 200
    assert response.get_json()["result"] == 120

def test_api_factorial_negative_error(client):
    """Factorial negatif sayı hatası (422) kontrolü."""
    response = client.post("/api/factorial", json={"n": -1})
    assert response.status_code == 422

def test_api_factorial_float_error(client):
    """Factorial float sayı hatası (422) kontrolü."""
    response = client.post("/api/factorial", json={"n": 2.5})
    assert response.status_code == 422

def test_api_resiliency(client):
    """Hatalı istekten sonra API'nin çalışmaya devam etmesi."""
    client.post("/api/factorial", json={"n": -1}) # Hata fırlat
    response = client.get("/api/health") # Hala ayakta mı?
    assert response.status_code == 200