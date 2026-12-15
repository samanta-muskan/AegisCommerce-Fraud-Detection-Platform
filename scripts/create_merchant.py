import argparse, secrets, hashlib
from dotenv import load_dotenv
from backend.storage import init_db, create_merchant
p=argparse.ArgumentParser(); p.add_argument('--name',required=True); a=p.parse_args()
load_dotenv(); init_db(); key='aegis_live_'+secrets.token_urlsafe(32)
mid=create_merchant(a.name,hashlib.sha256(key.encode()).hexdigest())
print('Merchant ID:',mid); print('API key (shown once):',key); print('Store securely; do not commit it to Git.')
