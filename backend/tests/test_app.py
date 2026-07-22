from fastapi.testclient import TestClient

from backend.app import app


client = TestClient(app)


def test_home_route():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "PhishGuard AI is running"
    }


def test_analyse_suspicious_email():
    response = client.post(
        "/analyse",
        json={
            "subject": "URGENT: Account suspended",
            "body": (
                "Verify your account immediately "
                "and confirm your password."
            ),
        },
    )

    assert response.status_code == 200

    result = response.json()

    assert result["risk_score"] >= 30
    assert result["classification"] in ["medium", "high"]
    assert len(result["indicators"]) > 0


def test_analyse_normal_email():
    response = client.post(
        "/analyse",
        json={
            "subject": "Lunch tomorrow",
            "body": "Are you free at 12:30?",
        },
    )

    assert response.status_code == 200

    result = response.json()

    assert result["risk_score"] == 0
    assert result["classification"] == "low"
    assert result["indicators"] == []


def test_missing_body_is_rejected():
    response = client.post(
        "/analyse",
        json={
            "subject": "Missing body"
        },
    )

    assert response.status_code == 422


