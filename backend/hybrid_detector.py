from backend.detector import analyse_email
from backend.ml_detector import analyse_email_with_ml


def analyse_email_hybrid(
    subject: str,
    body: str,
    sender: str = "",
    links: list[str] | None = None,
) -> dict:
    if links is None:
        links = []

    rule_result = analyse_email(
        subject=subject,
        body=body,
        sender=sender,
        links=links,
    )

    ml_result = analyse_email_with_ml(
        subject=subject,
        body=body,
    )

    rule_score = rule_result["risk_score"]
    ml_score = round(
        ml_result["phishing_probability"] * 100
    )

    final_score = round(
        (rule_score * 0.4) + (ml_score * 0.6)
    )

    if final_score >= 70:
        classification = "high"
    elif final_score >= 35:
        classification = "medium"
    else:
        classification = "low"

    return {
        "final_risk_score": final_score,
        "classification": classification,
        "rule_score": rule_score,
        "ml_score": ml_score,
        "ml_prediction": ml_result["classification"],
        "indicators": rule_result["indicators"],
    }