import json
import secrets
from fastapi import APIRouter, Depends, HTTPException
from core.database import db
from core.security import user
from core.schemas import Case
from rag.pipeline import analyze_case

router = APIRouter()

@router.post("/api/cases")
def analyze(a: Case, uid=Depends(user)):
    result = analyze_case(a)
    cid = secrets.token_hex(16)
    with db() as c:
        c.execute('INSERT INTO cases VALUES(?,?,?,?)', (cid, uid, a.title, json.dumps(result)))
    return {'id': cid, **result}

@router.get('/api/cases')
def cases(uid=Depends(user)):
    with db() as c:
        return [dict(r) for r in c.execute('SELECT id,title FROM cases WHERE uid=?', (uid,))]

@router.get('/api/cases/{cid}')
def case(cid: str, uid=Depends(user)):
    with db() as c:
        r = c.execute('SELECT report FROM cases WHERE id=? AND uid=?', (cid, uid)).fetchone()
    if not r:
        raise HTTPException(404, 'Case not found')
    return json.loads(r['report'])

@router.delete('/api/cases/{cid}')
def delete(cid: str, uid=Depends(user)):
    with db() as c:
        c.execute('DELETE FROM cases WHERE id=? AND uid=?', (cid, uid))
    return {'ok': True}
