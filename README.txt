AegisCommerce Fraud Detection API - Windows quick start

1) Open CMD in this folder:
py -3.12 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env

2) Edit .env. Set unique random values for AEGIS_ADMIN_TOKEN and AEGIS_DEMO_API_KEY.
3) Copy your fraud_data.csv into data\fraud_data.csv. It must contain labels/IDs/timestamp plus the 13 feature columns used by backend/main.py.
4) Train:
python ml\train.py
5) Run API:
uvicorn backend.main:app --reload --port 8000
6) API docs: http://127.0.0.1:8000/docs
7) Run dashboard in another CMD:
py -m http.server 5500 --directory frontend
Open http://127.0.0.1:5500 and enter AEGIS_DEMO_API_KEY from .env.

Create another merchant:
python scripts\create_merchant.py --name "Example Store"
The key is displayed once. Keep it secret.

Development starter only. Before production add PostgreSQL/migrations, TLS, managed secrets, rate limits, idempotency, signed/retried webhooks, audit logs, backups, monitoring, threshold calibration, security tests and integration tests. Do not store raw card data. Merchant backend should call AegisCommerce; never expose production API keys in browser code.
