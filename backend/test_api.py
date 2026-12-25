
from fastapi.testclient import TestClient
from main import app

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

    response = client.post("/detect", json=payload)

    assert response.status_code == 200
    assert "detected_pii" in response.json()


def test_mask_endpoint():
    payload = {
        "text": "My email is priya@example.com"
    }

    response = client.post("/mask", json=payload)

    assert response.status_code == 200
    assert "masked_text" in response.json()



def test_consent_endpoint():
    payload = {
        "user_id": "test_user",
        "purpose": "Testing",
        "consent_given": True
    }

    response = client.post("/consent", json=payload)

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
        }
    )

    response = client.get(f"/consent/{user_id}")

    assert response.status_code == 200
    assert len(response.json()) >= 1


def test_erasure_endpoint():
    user_id = "test_erase_user"

    client.post(
        "/consent",
        json={
            "user_id": user_id,
            "purpose": "Testing",
            "consent_given": True
        }
    )

    response = client.delete(f"/erase/{user_id}")

    assert response.status_code == 200
    assert response.json()["erasure_successful"] is True
    assert response.json()["consent_records_erased"] >= 1
