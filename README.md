# Cloud-Based Intrusion Detection System (IDS)

A simple **Cloud-Based IDS** built with **FastAPI + Machine Learning (Isolation Forest)**.

## ✨ Features
- Real-time API-based intrusion detection
- Signature-based detection (SQLi, XSS patterns)
- Anomaly detection using Isolation Forest
- Simple in-memory log storage (can be replaced with cloud DB)
- Middleware to monitor every HTTP request
- CORS enabled for frontend integration

## 📁 Project Structure

```bash
cloud_ids_project/
├── auth.py          # JWT helper (token generation)
├── database.py      # Simple log store
├── detection.py     # Signature + anomaly detection
├── main.py          # FastAPI app entrypoint
├── middleware.py    # Intrusion middleware
├── ml_model.py      # Isolation Forest model wrapper
├── schemas.py       # Pydantic models
├── utils.py         # Feature extraction
├── requirements.txt # Python dependencies
└── README.md
```

## ▶️ How to Run

```bash
# 1️⃣ Create virtual environment (optional)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 2️⃣ Install dependencies
pip install -r requirements.txt

# 3️⃣ (Optional) Train the ML model with dummy data
python ml_model.py

# 4️⃣ Run the FastAPI app
uvicorn main:app --reload
```

Open your browser at: `http://127.0.0.1:8000/docs` for Swagger UI.

## 🧪 Example Requests

### Detect Endpoint

```bash
curl -X POST "http://127.0.0.1:8000/detect"           -H "Content-Type: application/json"           -d "{\"data\": \"SELECT * FROM users WHERE id=1;\"}"
```

### Get Logs

```bash
curl "http://127.0.0.1:8000/logs"
```

## 🚀 Deployment

You can deploy this project easily on:

- Render
- Railway
- Azure App Service
- AWS EC2 / Lightsail / Elastic Beanstalk
- Google Cloud Run

Just push this folder to **GitHub**, connect your cloud platform, and use:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```
