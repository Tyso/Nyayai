import hashlib
import time
from fastapi import Request, HTTPException
from core.database import db

def digest(s):
    return hashlib.sha256(s.encode()).hexdigest()

def password(p, s):
    return hashlib.scrypt(p.encode(), salt=bytes.fromhex(s), n=16384, r=8, p=1).hex()

def user(r: Request):
    token = r.headers.get('Authorization', '').removeprefix('Bearer ')
    with db() as c:
        row = c.execute('SELECT uid FROM sessions WHERE token=? AND expires>?', (digest(token), int(time.time()))).fetchone()
    if not row:
        raise HTTPException(401, 'Sign in required')
    return row['uid']
