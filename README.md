# AegisCommerce Fraud Detection API (starter)

A multi-merchant FastAPI service. Each merchant sends transactions with an `X-API-Key`; data is isolated by merchant ID. SQLite is used for local development.

## Windows setup

```cmd
py -3.12 -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
copy .env.example .env
```

Edit `.env` and set unique long random values for `AEGIS_ADMIN_TOKEN` and `AEGIS_DEMO_API_KEY`. Put your generated `fraud_data.csv` in `data\fraud_data.csv`. It must include `is_fraud`, `transaction_id`, `user_id`, `transaction_time` and the 13 features in `backend/main.py`.

## Train and run

```cmd
python ml\train.py
uvicorn backend.main:app --reload --port 8000
```

Open `http://127.0.0.1:8000/docs` and `http://127.0.0.1:8000/health`.

## Demo merchant

Use the value of `AEGIS_DEMO_API_KEY` from `.env` as the `X-API-Key` header. Create another merchant:

```cmd
python scripts\create_merchant.py --name "Example Store"
```

The generated API key is shown once. Keep it on the merchant's server, never in public browser JavaScript.

## Score a transaction

`POST /v1/transactions/score`, headers `Content-Type: application/json` and `X-API-Key: YOUR_KEY`:

```json
{"external_transaction_id":"ORDER-1001","account_age_days":3,"total_transactions_user":1,"avg_amount_user":20,"amount":2500,"country":"NG","bin_country":"US","channel":"web","merchant_category":"electronics","promo_used":1,"avs_match":0,"cvv_result":0,"three_ds_flag":0,"shipping_distance_km":5000}
```

`GET /v1/merchant/summary` returns only the authenticated merchant's transactions. Admin endpoints require `X-Admin-Token`.

## Production work still required

Use PostgreSQL with migrations; TLS; managed secrets; request rate limits; idempotency; signed webhooks with retries; audit logs; backups; monitoring; model drift detection; threshold calibration; security testing; and integration tests. Do not collect or store raw payment-card data. A risk decision is a recommendation; the merchant/payment provider must enforce the checkout outcome.
