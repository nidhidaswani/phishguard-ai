def analyse_email(
    subject: str,
    body: str,
    sender: str = "",
    links: list[str] | None = None,
) -> dict:
    """
    Analyse an email using simple explainable phishing rules.

    Args:
        subject: The email subject line.
        body: The email body text.
        sender: The sender's email address.
        links: Any links found in the email.

    Returns:
        A dictionary containing the risk score, classification,
        and reasons the email was flagged.
    """

    if links is None:
        links = []

    text = f"{subject} {body}".lower()
    sender_lower = sender.lower()

    score = 0
    indicators = []

    urgency_words = [
        "urgent",
        "immediately",
        "act now",
        "account suspended",
        "final warning",
    ]

    credential_words = [
        "verify your account",
        "confirm your password",
        "reset your password",
        "enter your credentials",
    ]

    suspicious_sender_words = [
        "security",
        "support",
        "billing",
        "admin",
        "verification",
    ]

    trusted_domains = [
        "microsoft.com",
        "google.com",
        "apple.com",
        "paypal.com",
        "visa.com",
    ]

    suspicious_link_terms = [
        "login",
        "verify",
        "secure",
        "account",
        "password",
    ]

    suspicious_tlds = [
        ".xyz",
        ".click",
        ".top",
        ".zip",
    ]

    # Check for urgent or threatening language.
    for phrase in urgency_words:
        if phrase in text:
            score += 10
            indicators.append(
                f"Urgent language detected: '{phrase}'"
            )

    # Check for credential-related requests.
    for phrase in credential_words:
        if phrase in text:
            score += 20
            indicators.append(
                f"Credential request detected: '{phrase}'"
            )

    # Check whether the sender sounds official but uses an untrusted domain.
    if any(word in sender_lower for word in suspicious_sender_words):
        if not any(domain in sender_lower for domain in trusted_domains):
            score += 15
            indicators.append(
                "Sender uses a security-related name but an untrusted domain"
            )

    # Check every link included in the email.
    for link in links:
        link_lower = link.lower()

        if any(term in link_lower for term in suspicious_link_terms):
            score += 10
            indicators.append(
                f"Link contains a sensitive action word: '{link}'"
            )

        if any(link_lower.endswith(tld) for tld in suspicious_tlds):
            score += 15
            indicators.append(
                f"Link uses a suspicious domain ending: '{link}'"
            )

    # Ensure the score never exceeds 100.
    score = min(score, 100)

    if score >= 70:
        classification = "high"
    elif score >= 30:
        classification = "medium"
    else:
        classification = "low"

    return {
        "risk_score": score,
        "classification": classification,
        "indicators": indicators,
    }


if __name__ == "__main__":
    result = analyse_email(
        subject="URGENT: Account suspended",
        body=(
            "Verify your account immediately "
            "and confirm your password."
        ),
        sender="security@microsoft-help.xyz",
        links=["https://microsoft-help.xyz/login"],
    )

    print(result)