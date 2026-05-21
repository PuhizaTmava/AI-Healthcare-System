from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "AI Healthcare Backend is running"
    }


def test_get_doctors():
    response = client.get("/doctors/")

    assert response.status_code == 200


def test_ai_symptoms():
    response = client.post(
        "/ai/symptoms",
        json={
            "symptoms": "I have headache"
        }
    )

    assert response.status_code == 200