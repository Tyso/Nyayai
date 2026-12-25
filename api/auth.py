import secrets
import sqlite3
import hmac
import time
from fastapi import APIRouter, HTTPException, Request, Depends
from core.database import db
from core.security import digest, password, user
from core.schemas import Auth

router = APIRouter()

@router.post('/api/register')
def register(a: Auth):
    s = secrets.token_hex(16)
    try:
        with db() as c:
            c.execute('INSERT INTO users VALUES(?,?,?)', (secrets.token_hex(16), a.email.lower().strip(), s + ':' + password(a.password, s)))
    except sqlite3.IntegrityError:
        raise HTTPException(409, 'Account unavailable')
    return {'ok': True}

@router.post('/api/login')
def login(a: Auth):
    with db() as c:
        row = c.execute('SELECT * FROM users WHERE email=?', (a.email.lower().strip(),)).fetchone()
        if not row:
            raise HTTPException(401, 'Invalid credentials')
        s, p = row['password'].split(':')
        if not hmac.compare_digest(password(a.password, s), p):
            raise HTTPException(401, 'Invalid credentials')
        token = secrets.token_urlsafe(32)
        c.execute('INSERT INTO sessions VALUES(?,?,?)', (digest(token), row['id'], int(time.time()) + 3600))
    return {'token': token}

@router.post('/api/logout')
def logout(r: Request, uid=Depends(user)):
    with db() as c:
        c.execute('DELETE FROM sessions WHERE token=?', (digest(r.headers['Authorization'].removeprefix('Bearer ')),))
    return {'ok': True}
