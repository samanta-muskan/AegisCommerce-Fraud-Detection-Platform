# 🛡️ AegisCommerce – AI-Powered Fraud Detection Platform

**An ML-powered, multi-merchant fraud detection platform designed to identify suspicious e-commerce transactions, assess financial risks, and support secure payment decisions.**

<p align="center">

**Python | FastAPI | Scikit-learn | Pandas | SQLite | HTML | CSS | JavaScript**

</p>

---

## 📌 Project Overview

AegisCommerce is an AI-powered fraud detection platform designed to integrate with existing e-commerce systems.

It provides a REST API through which merchants can submit transaction information and receive fraud probability estimates, risk scores, and automated risk decisions.

The platform also includes a merchant security dashboard for monitoring transactions, reviewing suspicious activities, exploring fraud analytics, and testing transaction scenarios.

The project demonstrates how machine learning, backend API development, authentication, database management, and frontend technologies can work together to support e-commerce transaction security.

## 🎯 Key Features

- **Machine Learning Fraud Detection:** Uses a trained Random Forest model to estimate the probability of fraudulent transactions.
- **Transaction Risk Scoring:** Converts model predictions into understandable risk scores.
- **Automated Risk Decisions:** Classifies transactions into APPROVE, REVIEW, or BLOCK categories.
- **Merchant API Integration:** Provides REST API endpoints for transaction scoring.
- **Merchant Authentication:** Uses API keys to authenticate merchant requests.
- **Merchant Data Isolation:** Maintains merchant-specific transaction records and summaries.
- **Security Dashboard:** Provides a web interface for monitoring transaction activity.
- **Fraud Alerts:** Displays recent blocked and suspicious transactions.
- **Transaction Analytics:** Includes transaction trends, geographic origins, and merchant-category patterns.
- **Date Range Filters:** Supports 24-hour, 7-day, and 30-day dashboard filtering.
- **Transaction Tester:** Allows merchants to submit test transactions through the dashboard.
- **AI Security Guide:** Provides rule-based assistance for understanding platform features and risk decisions.
- **API Documentation:** Provides interactive API documentation through Swagger UI.
- **Persistent Transaction History:** Stores transaction decisions and risk information in SQLite.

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
             Authentication
                      |
                      v
             Input Validation
                      |
                      v
           Machine Learning Model
                      |
                      v
              Fraud Probability
                      |
                      v
               Risk Scoring
                      |
                      v
              Decision Engine
                      |
          +-----------+-----------+
          |                       |
          v                       v
     SQLite Database        API Response
          |                       |
          +-----------+-----------+
                      |
                      v
              Security Dashboard
                      |
          +-----------+-----------+
          |           |           |
          v           v           v
       Analytics    Alerts    Transactions
```

## 🧰 Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | FastAPI |
| Machine Learning | Scikit-learn |
| Model | Random Forest Classifier |
| Data Processing | Pandas, NumPy |
| Model Serialization | Joblib |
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
├── models/
│   └── fraud_model.pkl
│
├── data/
│   ├── fraud_data.csv
│   └── aegiscommerce.db
│
├── scripts/
│
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

**Note:** The SQLite database is created locally at runtime. The trained model and dataset are required locally but are excluded from Git by the project's ignore rules. Generate or obtain these files before running the application.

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

Create a local environment file:

```bash
copy .env.example .env
```

Configure the required values in `.env`, including:

- `AEGIS_ADMIN_TOKEN`
- `AEGIS_DEMO_API_KEY`
- `AEGIS_DB_PATH`
- `AEGIS_MODEL_PATH`
- `AEGIS_DATA_PATH`
- `AEGIS_ENABLE_SIMULATOR`
- `AEGIS_ALLOWED_ORIGINS`

Use your own secure credentials. Never publish your actual `.env` file or share production API keys.

### 7. Prepare the machine learning model

Ensure the training dataset is available at the configured data path.

Run:

```bash
python ml/train.py
```

The trained model is saved to:

```text
models/fraud_model.pkl
```

### 8. Start the backend server

From the project root:

```bash
python -m uvicorn backend.main:app --reload --port 8000
```

The backend API will be available at:

```text
http://127.0.0.1:8000
```

### 9. Start the frontend dashboard

Open a second terminal and navigate to the frontend directory:

```bash
cd frontend
```

Start the local frontend server:

```bash
python -m http.server 5502 --bind 127.0.0.1
```

Open the dashboard:

```text
http://127.0.0.1:5502/
```

Keep both backend and frontend terminal windows running.

## 🌐 Application URLs

| Service | URL |
|---|---|
| Frontend Dashboard | http://127.0.0.1:5502/ |
| Backend API | http://127.0.0.1:8000 |
| Swagger Documentation | http://127.0.0.1:8000/docs |
| ReDoc Documentation | http://127.0.0.1:8000/redoc |
| Health Check | http://127.0.0.1:8000/health |

## 🔌 API Endpoints

The platform exposes the following API routes:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | API service information |
| GET | `/health` | Backend and model health status |
| POST | `/v1/transactions/score` | Score an incoming transaction |
| GET | `/v1/merchant/summary` | Retrieve authenticated merchant summary |
| POST | `/admin/merchants` | Create a merchant |
| GET | `/admin/transactions` | Retrieve administrative transaction records |
| POST | `/admin/transactions/{tid}/label` | Add an analyst label to a transaction |
| GET | `/dev/simulate-order` | Simulate an incoming order when enabled |

Merchant-protected endpoints use the `X-API-Key` request header. Administrative endpoints use the `X-Admin-Token` header.

### Transaction Scoring Example

**Endpoint:**

```http
POST /v1/transactions/score
```

**Headers:**

```http
Content-Type: application/json
X-API-Key: YOUR_MERCHANT_API_KEY
```

**Example JSON request:**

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

**Example response:**

```json
{
  "transaction_record_id": 39,
  "merchant": "Demo Merchant",
  "external_transaction_id": "ORDER-1001",
  "fraud_probability": 0.99,
  "risk_score": 99,
  "decision": "BLOCK"
}
```

The response above illustrates the format of a scoring result. Actual predictions depend on the submitted transaction features and trained model.

## 🚦 Risk Classification

AegisCommerce applies the following risk thresholds:

| Risk Score | Decision | Meaning |
|---|---|---|
| Below 40% | APPROVE | Lower-risk transaction |
| 40% to below 70% | REVIEW | Requires additional review |
| 70% or above | BLOCK | High-risk transaction |

## 📊 Machine Learning Model

The platform uses a Random Forest classifier trained on transaction data.

The model evaluates transaction-related features to estimate the probability of fraud.

### Model Evaluation

The following metrics were obtained during the project's model evaluation:

| Metric | Result |
|---|---:|
| Fraud Precision | 0.93 |
| Fraud Recall | 0.64 |
| Fraud F1-score | 0.76 |
| ROC-AUC | 0.9603 |
| PR-AUC | 0.8139 |

**Note:** These are results from the project's existing evaluation. Model performance may differ on new or real-world transaction data.

## 📈 Dashboard Modules

The AegisCommerce dashboard includes:

- **Overview:** Transaction counts, blocked transactions, block rate, average risk, and pending reviews.
- **Fraud Alerts:** Recent BLOCK and REVIEW decisions.
- **Transactions:** Merchant transaction history.
- **Analytics:** Transaction trends, geographic origins, and merchant-category patterns.
- **Rules:** Risk classification thresholds.
- **Settings:** Backend connection and merchant API-key configuration.
- **Transaction Tester:** Interactive transaction scoring.
- **AI Security Guide:** Rule-based answers about the platform.

## 🚧 Development Roadmap

- [x] FastAPI backend implementation
- [x] Machine learning training pipeline
- [x] Merchant API authentication
- [x] Transaction scoring API
- [x] Merchant-specific transaction storage
- [x] SQLite database integration
- [x] Web-based security dashboard
- [x] Interactive transaction tester
- [x] Dashboard analytics and date filters
- [x] Fraud alerts and transaction history
- [x] Swagger API documentation
- [ ] Product authenticity verification
- [ ] Automated unit and integration test suite
- [ ] Advanced transaction explainability
- [ ] Production security hardening
- [ ] Cloud deployment
- [ ] Integration with real e-commerce platforms

## 🔒 Security Considerations

- Store API keys and administrator tokens in environment variables.
- Never commit `.env` files or expose credentials.
- Use HTTPS for production deployments.
- Implement API rate limiting.
- Keep merchant transaction data isolated.
- Validate incoming transaction data.
- Apply appropriate database security and backup practices.
- Perform security testing before production deployment.

The current implementation is a functional project prototype. Additional security, scalability, monitoring, and deployment work is necessary before commercial production use.

## 📌 Current Project Status

**Status: Functional Prototype – Active Development**

AegisCommerce currently includes a working machine learning fraud detection service, authenticated merchant API, transaction database, and interactive security dashboard.

The project demonstrates an end-to-end approach to transaction fraud detection using machine learning and backend integration.

Future development will focus on product authenticity verification, explainable fraud predictions, automated testing, production security, and real-world e-commerce integration.

## 👩‍💻 Author

**Muskan Samanta**

B.Tech – Computer Science and Engineering (AI & ML)

GitHub: [samanta-muskan](https://github.com/samanta-muskan)

---

⭐ If you find this project interesting, consider giving the repository a star!
