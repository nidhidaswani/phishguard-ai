from backend.detector import analyse_email

def test_suspicious_email_is_medium_or_high():
    result = analyse_email(
        subject="URGENT: Account suspended",
        body="Verify your account immediately and confirm your password.",
    )

    assert result["risk_score"] >= 30
    assert result["classification"] in ["medium", "high"]
    assert len(result["indicators"]) > 0


def test_normal_email_is_low_risk():
    result = analyse_email(
        subject="Lunch tomorrow",
        body="Are you free at 12:30? We can meet near the office.",
    )

    assert result["risk_score"] < 30
    assert result["classification"] == "low"
    assert result["indicators"] == []


def test_credential_request_adds_points():
    result = analyse_email(
        subject="Account check",
        body="Please confirm your password.",
    )

    assert result["risk_score"] >= 20
    assert any(
        "Credential request detected" in indicator
        for indicator in result["indicators"]
    )

def test_suspicious_sender_and_link_are_flagged():
    result = analyse_email(
        subject="Account verification",
        body="Please review your account.",
        sender="security@microsoft-help.xyz",
        links=["https://microsoft-help.xyz/login"],
    )

    assert result["risk_score"] >= 25
    assert len(result["indicators"]) >= 2
