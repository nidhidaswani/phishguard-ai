# PhishGuard AI

An AI-powered phishing detection tool that combines **machine learning** with **explainable rule-based analysis** to identify suspicious emails.

## Features

- Detect phishing emails using a trained Machine Learning model
- Explain why an email is suspicious using rule-based detection
- Chrome Extension for analysing emails
- Automatic Gmail email extraction
- FastAPI backend
- Confidence score from 0–100
- Hybrid scoring combining AI and cybersecurity rules

---

## Technologies

### Backend
- Python
- FastAPI
- scikit-learn
- pandas
- joblib

### Machine Learning
- TF-IDF Vectorizer
- Logistic Regression
- Kaggle Phishing Email Dataset

### Frontend
- HTML
- CSS
- JavaScript
- Chrome Extension (Manifest V3)

---

## Project Structure

```
phishguard-ai
│
├── backend
│   ├── app.py
│   ├── detector.py
│   ├── model.py
│   └── models/
│
├── extension
│   ├── manifest.json
│   ├── popup.html
│   ├── popup.js
│   ├── content.js
│   └── styles.css
│
├── training
│   ├── data/
│   ├── train_model.py
│   └── inspect_features.py
│
└── README.md
```

---

## Machine Learning Pipeline

1. Load phishing dataset
2. Split into training and testing data
3. Convert email text into TF-IDF features
4. Train Logistic Regression model
5. Evaluate model
6. Save trained model
7. Use model inside FastAPI
8. Combine ML prediction with explainable phishing rules

---

## Model Performance

| Metric | Score |
|---------|-------|
| Accuracy | 98.0% |
| Precision | 97.8% |
| Recall | 98.5% |
| F1 Score | 98.1% |

---

## Example Output

```json
{
  "final_risk_score": 98,
  "classification": "high",
  "rule_score": 95,
  "ml_score": 100,
  "ml_prediction": "phishing",
  "indicators": [
    "Urgent language detected",
    "Credential request detected",
    "Suspicious sender",
    "Suspicious login link"
  ]
}
```

---

## Running the Backend

```bash
cd backend

source .venv/bin/activate

uvicorn app:app --reload
```

Backend:

```
http://127.0.0.1:8000
```

---

## Running the Chrome Extension

1. Open Chrome
2. Navigate to:

```
chrome://extensions
```

3. Enable **Developer Mode**
4. Click **Load unpacked**
5. Select the `extension` folder
6. Open Gmail
7. Click the PhishGuard AI extension
8. Analyse the currently opened email

---

## Future Improvements

- Outlook support
- Live URL reputation lookup
- Domain age checks
- WHOIS integration
- VirusTotal integration
- Email attachment analysis
- Transformer-based phishing classifier (BERT)
- Cloud deployment

---

## Author

**Nidhi Daswani**
