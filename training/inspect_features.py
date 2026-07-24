from pathlib import Path

import joblib
import numpy as np


models_directory = Path("models")

model = joblib.load(
    models_directory / "phishing_model.joblib"
)

vectorizer = joblib.load(
    models_directory / "tfidf_vectorizer.joblib"
)

feature_names = np.array(
    vectorizer.get_feature_names_out()
)

coefficients = model.coef_[0]

top_phishing_indexes = np.argsort(
    coefficients
)[-20:][::-1]


print("Top words associated with phishing")

for index in top_phishing_indexes:
    print(
        f"{feature_names[index]:<20} "
        f"{coefficients[index]:.4f}"
    )
