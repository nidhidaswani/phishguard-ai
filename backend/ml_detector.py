from pathlib import Path

import joblib


MODELS_DIRECTORY = Path("models")

MODEL_PATH = MODELS_DIRECTORY / "phishing_model.joblib"
VECTORIZER_PATH = MODELS_DIRECTORY / "tfidf_vectorizer.joblib"


model = joblib.load(MODEL_PATH)
vectorizer = joblib.load(VECTORIZER_PATH)


def analyse_email_with_ml(
    subject: str,
    body: str,
) -> dict:
    email_text = f"{subject} {body}"

    email_vector = vectorizer.transform(
        [email_text]
    )

    prediction = model.predict(
        email_vector
    )[0]

    probabilities = model.predict_proba(
        email_vector
    )[0]

    legitimate_probability = probabilities[0]
    phishing_probability = probabilities[1]

    classification = (
        "phishing"
        if prediction == 1
        else "legitimate"
    )

    return {
        "prediction": int(prediction),
        "classification": classification,
        "phishing_probability": round(
            float(phishing_probability),
            4,
        ),
        "legitimate_probability": round(
            float(legitimate_probability),
            4,
        ),
    }


if __name__ == "__main__":
    result = analyse_email_with_ml(
        subject="Urgent account warning",
        body=(
            "Click the link immediately to verify "
            "your account and avoid suspension."
        ),
    )

    print(result)