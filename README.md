# 🛡️ AegisCommerce – AI-Powered Fraud Detection Platform

**An AI-powered fraud detection platform designed to help e-commerce businesses identify suspicious transactions, assess financial risks, and improve payment security.**

<p align="center">
  <strong>Python | FastAPI | Machine Learning | SQLite | HTML | JavaScript</strong>
</p>

---

## 📌 Project Overview

AegisCommerce is a machine learning-powered fraud detection platform designed for integration with existing e-commerce platforms.

The system provides a fraud detection API through which merchants can submit transaction information and receive risk assessments. It also includes merchant-specific transaction management and a web-based security dashboard.

The project is currently under development, with additional features and production improvements planned.

## 🎯 Key Features

- **AI-Based Fraud Detection:** Machine learning model for identifying potentially fraudulent transactions.
- **Transaction Risk Scoring:** Evaluates transaction information and generates fraud risk predictions.
- **Merchant API Integration:** Allows e-commerce merchants to submit transactions through an API.
- **Merchant Data Isolation:** Separates transaction records by merchant.
- **Security Dashboard:** Provides a web interface for interacting with the fraud detection service.
- **Transaction Management:** Supports merchant-specific transaction summaries.
- **API Authentication:** Uses merchant API keys and administrator authentication.
- **Model Training:** Includes a machine learning training pipeline.

## 🏗️ System Architecture

```text
          E-Commerce Platform
                   |
                   v
           Merchant API Key
                   |
                   v
             FastAPI Backend
                   |
          +--------+--------+
          |                 |
          v                 v
    Transaction         Merchant
    Validation          Authentication
          |                 |
          +--------+--------+
                   |
                   v
          Machine Learning Model
                   |
                   v
            Fraud Prediction
                   |
                   v
             Risk Assessment
                   |
                   v
           SQLite Database
                   |
                   v
             Security Dashboard
```

## 🧰 Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend | FastAPI |
| Machine Learning | Scikit-learn |
| Data Processing | Pandas, NumPy |
| Model Storage | Joblib |
| Database | SQLite |
| Frontend | HTML, CSS, JavaScript |
| API Testing | Swagger UI |
| Version Control | Git, GitHub |

## 📂 Project Structure

```text
AegisCommerce/
│
├── backend/
│   ├── __init__.py
│   ├── main.py
│   └── storage.py
│
├── frontend/
│   └── index.html
│
├── ml/
│   └── train.py
│
├── data/
│   └── fraud_data.csv
│
├── models/
│   └── (generated model)
│
├── scripts/
│   └── create_merchant.py
│
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/samanta-muskan/AegisCommerce-Fraud-Detection-Platform.git
```

### 2. Navigate to the project directory

```bash
cd AegisCommerce-Fraud-Detection-Platform
```

### 3. Create a virtual environment

Python 3.12 is recommended for the current setup.

```bash
py -3.12 -m venv .venv
```

### 4. Activate the environment

Windows:

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 6. Configure environment variables

```bash
copy .env.example .env
```

Update the `.env` file with your own secure administrator token and merchant API key.

Never publish your actual `.env` file or credentials.

### 7. Train the machine learning model

```bash
python ml/train.py
```

The trained model is saved to:

```text
models/fraud_model.pkl
```

### 8. Start the backend server

```bash
uvicorn backend.main:app --reload --port 8000
```

## 🌐 Access the Application

After starting the backend:

| Service | URL |
|---|---|
| API Server | http://127.0.0.1:8000 |
| Swagger API Documentation | http://127.0.0.1:8000/docs |
| Health Check | http://127.0.0.1:8000/health |

Open the frontend dashboard from the project folder using your browser or a local development server.

## 🔌 API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/v1/transactions/score` | Submit and score a transaction |
| GET | `/v1/merchants/summary` | Retrieve merchant transaction summary |

### Transaction Scoring

Example request:

```http
POST /v1/transactions/score
Content-Type: application/json
X-API-Key: YOUR_MERCHANT_API_KEY
```

Example JSON:

```json
{
  "external_transaction_id": "ORDER-1001",
  "account_age_days": 3,
  "total_transactions_user": 1,
  "avg_amount_user": 20,
  "amount": 2500,
  "country": "NG",
  "bin_country": "US",
  "channel": "web",
  "merchant_category": "electronics",
  "promo_used": 1,
  "avs_match": 0,
  "cvv_result": 0,
  "three_ds_flag": 0,
  "shipping_distance_km": 5000
}
```

The API returns a transaction risk assessment based on the trained model and application logic.

## 🚧 Development Roadmap

- [x] Initial FastAPI backend
- [x] Initial machine learning training pipeline
- [x] Merchant API authentication
- [x] Initial transaction scoring API
- [x] Initial web dashboard
- [x] GitHub repository setup
- [ ] Advanced transaction analytics
- [ ] Improved fraud detection model evaluation
- [ ] Product authenticity verification
- [ ] Automated testing and security improvements
- [ ] Production deployment
- [ ] Integration with real e-commerce platforms

*Note: This roadmap describes development goals; planned features are not necessarily implemented yet.*

## 🔒 Security Considerations

- Keep administrator tokens and merchant API keys private.
- Never commit `.env` files.
- Use HTTPS in production.
- Implement appropriate API rate limiting.
- Validate transaction inputs.
- Conduct security testing before production deployment.

## 📈 Current Project Status

**Status: Active Development**

AegisCommerce currently provides a starter fraud detection API, machine learning training pipeline, merchant authentication and a web dashboard.

Additional analytics, product authenticity capabilities, production security measures and deployment work remain under development.

## 👩‍💻 Author

**Muskan Samanta**

B.Tech – Computer Science and Engineering (AI & ML)

GitHub: https://github.com/samanta-muskan

---

⭐ If you find this project interesting, consider giving the repository a star!

