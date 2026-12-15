import os, sqlite3, json
from pathlib import Path
from datetime import datetime, timezone
DB = Path(os.getenv("AEGIS_DB_PATH", "data/aegiscommerce.db"))

def connect():
    DB.parent.mkdir(parents=True, exist_ok=True)
    c = sqlite3.connect(DB); c.row_factory = sqlite3.Row
    return c

def init_db():
    with connect() as c:
        c.executescript('''
        CREATE TABLE IF NOT EXISTS merchants(id INTEGER PRIMARY KEY, name TEXT NOT NULL, api_key_hash TEXT UNIQUE NOT NULL, is_active INTEGER DEFAULT 1, created_at TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS transactions(id INTEGER PRIMARY KEY, merchant_id INTEGER NOT NULL, external_transaction_id TEXT, amount REAL NOT NULL, fraud_probability REAL NOT NULL, risk_score REAL NOT NULL, decision TEXT NOT NULL, payload_json TEXT NOT NULL, created_at TEXT NOT NULL, analyst_label INTEGER, FOREIGN KEY(merchant_id) REFERENCES merchants(id));
        CREATE INDEX IF NOT EXISTS idx_tx_merchant ON transactions(merchant_id, id DESC);
        ''')

def create_merchant(name, key_hash):
    with connect() as c:
        cur=c.execute("INSERT INTO merchants(name,api_key_hash,created_at) VALUES(?,?,?)",(name,key_hash,datetime.now(timezone.utc).isoformat())); c.commit(); return cur.lastrowid

def get_merchant_by_hash(key_hash):
    with connect() as c:
        r=c.execute("SELECT id,name,is_active FROM merchants WHERE api_key_hash=?",(key_hash,)).fetchone(); return dict(r) if r else None

def save_tx(mid, ext, amount, prob, risk, decision, payload):
    with connect() as c:
        cur=c.execute("INSERT INTO transactions(merchant_id,external_transaction_id,amount,fraud_probability,risk_score,decision,payload_json,created_at) VALUES(?,?,?,?,?,?,?,?)",(mid,ext,amount,prob,risk,decision,json.dumps(payload),datetime.now(timezone.utc).isoformat())); c.commit(); return cur.lastrowid

def summary(mid):
    with connect() as c:
        grouped=c.execute("SELECT decision,COUNT(*) n FROM transactions WHERE merchant_id=? GROUP BY decision",(mid,)).fetchall()
        recent=c.execute("SELECT id,external_transaction_id,amount,risk_score,fraud_probability,decision,payload_json,created_at FROM transactions WHERE merchant_id=? ORDER BY id DESC LIMIT 100",(mid,)).fetchall()
    counts={"APPROVE":0,"REVIEW":0,"BLOCK":0}
    for r in grouped: counts[r['decision']]=r['n']
    return {"total_transactions":sum(counts.values()),"decisions":counts,"recent_transactions":[{**dict(r), "payload": json.loads(r["payload_json"])} for r in recent]}
