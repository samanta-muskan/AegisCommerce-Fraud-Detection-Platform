import os, secrets, hashlib, hmac
from pathlib import Path
import joblib, pandas as pd
from dotenv import load_dotenv
from fastapi import FastAPI, Depends, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, ConfigDict
from backend.storage import init_db, create_merchant, get_merchant_by_hash, save_tx, summary, connect

load_dotenv()
ROOT=Path(__file__).resolve().parents[1]
MODEL_PATH=Path(os.getenv("AEGIS_MODEL_PATH",ROOT/"models/fraud_model.pkl"))
DATA_PATH=Path(os.getenv("AEGIS_DATA_PATH",ROOT/"data/fraud_data.csv"))
app=FastAPI(title="AegisCommerce Fraud Detection API",version="2.0.0",description="Multi-merchant transaction risk scoring service")
origins=[x.strip() for x in os.getenv("AEGIS_ALLOWED_ORIGINS","http://127.0.0.1:5500,http://localhost:5500").split(",") if x.strip()]
app.add_middleware(CORSMiddleware,allow_origins=origins,allow_credentials=False,allow_methods=["GET","POST"],allow_headers=["Content-Type","X-API-Key","X-Admin-Token"])
model=None; dataset=None
class Tx(BaseModel):
    model_config=ConfigDict(extra="forbid")
    external_transaction_id:str|None=Field(default=None,max_length=128)
    account_age_days:int=Field(ge=0); total_transactions_user:int=Field(ge=0)
    avg_amount_user:float=Field(ge=0); amount:float=Field(gt=0)
    country:str; bin_country:str; channel:str; merchant_category:str
    promo_used:int=Field(ge=0,le=1); avs_match:int=Field(ge=0,le=1)
    cvv_result:int=Field(ge=0,le=1); three_ds_flag:int=Field(ge=0,le=1)
    shipping_distance_km:float=Field(ge=0)
class Label(BaseModel): is_fraud:int=Field(ge=0,le=1)
def digest(s): return hashlib.sha256(s.encode()).hexdigest()
def merchant_auth(x_api_key:str|None=Header(default=None,alias="X-API-Key")):
    if not x_api_key: raise HTTPException(401,"Missing X-API-Key header")
    m=get_merchant_by_hash(digest(x_api_key))
    if not m or not m['is_active']: raise HTTPException(401,"Invalid or inactive API key")
    return m
def admin_auth(x_admin_token:str|None=Header(default=None,alias="X-Admin-Token")):
    expected=os.getenv("AEGIS_ADMIN_TOKEN","")
    if not expected or not x_admin_token or not hmac.compare_digest(expected,x_admin_token): raise HTTPException(401,"Invalid admin token")
    return True
@app.on_event("startup")
def startup():
    global model,dataset
    init_db()
    demo=os.getenv("AEGIS_DEMO_API_KEY","").strip()
    if demo and not get_merchant_by_hash(digest(demo)): create_merchant("Demo Merchant",digest(demo))
    if MODEL_PATH.exists(): model=joblib.load(MODEL_PATH)
    if os.getenv("AEGIS_ENABLE_SIMULATOR","false").lower()=="true" and DATA_PATH.exists(): dataset=pd.read_csv(DATA_PATH)
def decide(p):
    score=round(p*100,2)
    return score, "BLOCK" if score>=70 else "REVIEW" if score>=40 else "APPROVE"
@app.get("/")
def home(): return {"service":"AegisCommerce","version":app.version,"model_loaded":model is not None,"docs":"/docs"}
@app.get("/health")
def health(): return {"status":"ok","model_loaded":model is not None}
@app.post("/v1/transactions/score")
def score(tx:Tx,m=Depends(merchant_auth)):
    if model is None: raise HTTPException(503,"Model not loaded. Run python ml/train.py first.")
    payload=tx.model_dump(exclude={"external_transaction_id"})
    try: p=float(model.predict_proba(pd.DataFrame([payload]))[0][1])
    except Exception as e: raise HTTPException(422,f"Model feature mismatch: {e}")
    risk,decision=decide(p)
    rid=save_tx(m['id'],tx.external_transaction_id,tx.amount,p,risk,decision,payload)
    return {"transaction_record_id":rid,"merchant":m['name'],"external_transaction_id":tx.external_transaction_id,"fraud_probability":round(p,4),"risk_score":risk,"decision":decision}
@app.get("/v1/merchant/summary")
def merchant_summary(m=Depends(merchant_auth)): return summary(m['id'])
@app.post("/admin/merchants")
def new_merchant(body:dict,_=Depends(admin_auth)):
    name=str(body.get('name','')).strip()
    if not name: raise HTTPException(422,"Merchant name is required")
    key="aegis_live_"+secrets.token_urlsafe(32)
    mid=create_merchant(name,digest(key))
    return {"merchant_id":mid,"name":name,"api_key":key,"warning":"Copy this key now; it is shown only once."}
@app.get("/admin/transactions")
def all_transactions(limit:int=100,_=Depends(admin_auth)):
    limit=max(1,min(limit,500))
    with connect() as c: rows=c.execute("SELECT t.id,m.name merchant,t.external_transaction_id,t.amount,t.risk_score,t.fraud_probability,t.decision,t.created_at FROM transactions t JOIN merchants m ON m.id=t.merchant_id ORDER BY t.id DESC LIMIT ?",(limit,)).fetchall()
    return {"items":[dict(r) for r in rows]}
@app.post("/admin/transactions/{tid}/label")
def label(tid:int,body:Label,_=Depends(admin_auth)):
    with connect() as c: cur=c.execute("UPDATE transactions SET analyst_label=? WHERE id=?",(body.is_fraud,tid)); c.commit()
    if cur.rowcount==0: raise HTTPException(404,"Transaction not found")
    return {"transaction_record_id":tid,"analyst_label":body.is_fraud}
@app.get("/dev/simulate-order")
def simulate(_=Depends(admin_auth)):
    if dataset is None or model is None: raise HTTPException(404,"Simulator disabled or dataset/model missing")
    row=dataset.sample(1).iloc[0]
    cols=["account_age_days","total_transactions_user","avg_amount_user","amount","country","bin_country","channel","merchant_category","promo_used","avs_match","cvv_result","three_ds_flag","shipping_distance_km"]
    payload={k:(int(row[k]) if k in ["account_age_days","total_transactions_user","promo_used","avs_match","cvv_result","three_ds_flag"] else float(row[k]) if k in ["avg_amount_user","amount","shipping_distance_km"] else str(row[k])) for k in cols}
    p=float(model.predict_proba(pd.DataFrame([payload]))[0][1]); risk,decision=decide(p)
    return {"transaction":payload,"fraud_probability":round(p,4),"risk_score":risk,"decision":decision}
