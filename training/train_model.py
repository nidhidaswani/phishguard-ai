import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report,
)
import joblib
from pathlib import Path


# Load the dataset
df = pd.read_csv("training/data/Phishing_Email.csv")

# Inputs (the email text)
X = df["text_combined"]

# Outputs (0 = legitimate, 1 = phishing)
y = df["label"]

# Split into training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
)

print(f"Training emails: {len(X_train)}")
print(f"Testing emails: {len(X_test)}")


# Convert text into numerical features
vectorizer = TfidfVectorizer(
    stop_words="english",
    max_features=5000,
)

X_train_vectorised = vectorizer.fit_transform(X_train)

X_test_vectorised = vectorizer.transform(X_test)

print(f"Training matrix shape: {X_train_vectorised.shape}")
print(f"Testing matrix shape: {X_test_vectorised.shape}")

# Create the model
model = LogisticRegression(
    random_state=42,
    max_iter=1000,
)

# Train the model
model.fit(
    X_train_vectorised,
    y_train,
)

print("Model training complete.")

# Make predictions on unseen test emails
y_pred = model.predict(X_test_vectorised)

# Calculate evaluation metrics
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)

print("\nEvaluation metrics")
print(f"Accuracy:  {accuracy:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall:    {recall:.4f}")
print(f"F1 score:  {f1:.4f}")

print("\nConfusion matrix")
print(confusion_matrix(y_test, y_pred))

print("\nClassification report")
print(classification_report(y_test, y_pred))


models_directory = Path("models")
models_directory.mkdir(exist_ok=True)

joblib.dump(
    model,
    models_directory / "phishing_model.joblib",
)

joblib.dump(
    vectorizer,
    models_directory / "tfidf_vectorizer.joblib",
)

print("\nModel and vectorizer saved successfully.")

