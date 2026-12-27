
from fastapi.testclient import TestClient
from main import app

API_KEY = "dpdp_shield_dev_key_2026_secure"

headers = {
    "X-API-Key": API_KEY
}

client = TestClient(app)


def test_home_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["message"] == "Welcome to DPDP-Shield API"


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_detect_endpoint():
    payload = {
        "text": "My email is priya@example.com"
    }

    response = client.post(
        "/detect",
        json=payload,
        headers=headers
    )

    assert response.status_code == 200
    assert "detected_pii" in response.json()


def test_mask_endpoint():
    payload = {
        "text": "My email is priya@example.com"
    }

    response = client.post(
        "/mask",
        json=payload,
        headers=headers
    )

    assert response.status_code == 200
    assert "masked_text" in response.json()


def test_consent_endpoint():
    payload = {
        "user_id": "test_user",
        "purpose": "Testing",
        "consent_given": True
    }

    response = client.post(
        "/consent",
        json=payload,
        headers=headers
    )

    assert response.status_code == 200

    data = response.json()
    consent_record = data["consent_record"]

    assert data["message"] == "Consent recorded successfully"
    assert consent_record["user_id"] == "test_user"
    assert consent_record["purpose"] == "Testing"
    assert consent_record["consent_given"] is True
    assert "consent_id" in consent_record
    assert "timestamp" in consent_record


def test_get_consent_endpoint():
    user_id = "test_get_user"

    client.post(
        "/consent",
        json={
            "user_id": user_id,
            "purpose": "Testing",
            "consent_given": True
        },
        headers=headers
    )

    response = client.get(
        f"/consent/{user_id}",
        headers=headers
    )

    assert response.status_code == 200
    assert len(response.json()["consent_records"]) >= 1


def test_erasure_endpoint():
    user_id = "test_erase_user"

    client.post(
        "/consent",
        json={
            "user_id": user_id,
            "purpose": "Testing",
            "consent_given": True
        },
        headers=headers
    )

    response = client.delete(
        f"/erase/{user_id}",
        headers=headers
    )

    assert response.status_code == 200
    assert response.json()["erasure_successful"] is True
    assert response.json()["consent_records_erased"] >= 1


def test_detect_without_api_key():
    payload = {
        "text": "My email is priya@example.com"
    }

    response = client.post(
        "/detect",
        json=payload
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid or missing API Key"


def test_detect_with_invalid_api_key():
    payload = {
        "text": "My email is priya@example.com"
    }

    invalid_headers = {
        "X-API-Key": "wrong_api_key"
    }

    response = client.post(
        "/detect",
        json=payload,
        headers=invalid_headers
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid or missing API Key"


def test_mask_without_api_key():
    response = client.post(
        "/mask",
        json={"text": "My email is priya@example.com"}
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid or missing API Key"


def test_mask_with_invalid_api_key():
    invalid_headers = {
        "X-API-Key": "wrong_api_key"
    }

    response = client.post(
        "/mask",
        json={"text": "My email is priya@example.com"},
        headers=invalid_headers
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid or missing API Key"

def test_detect_rate_limit():
    for _ in range(11):
        response = client.post(
            "/detect",
            json={"text": "My email is priya@example.com"},
            headers=headers
        )

    assert response.status_code == 429


def test_mask_rate_limit():
    for _ in range(11):
        response = client.post(
            "/mask",
            json={"text": "My email is priya@example.com"},
            headers=headers
        )

    assert response.status_code == 429


def test_consent_rate_limit():
    for _ in range(6):
        response = client.post(
            "/consent",
            json={
                "user_id": "rate_limit_user",
                "purpose": "Testing",
                "consent_given": True
            },
            headers=headers
        )

    assert response.status_code == 429


def test_erasure_rate_limit():
    for _ in range(6):
        response = client.delete(
            "/erase/rate_limit_user",
            headers=headers
        )

    assert response.status_code == 429