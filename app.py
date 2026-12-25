"""FastAPI entry point: configure application and register routes."""
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from core.config import ROOT
from core.database import initialize
from api import auth, cases, documents

initialize()
app = FastAPI(title='NyayaAI', docs_url=None, redoc_url=None)
app.mount('/static', StaticFiles(directory=ROOT / 'static'), name='static')
for module in (auth, cases, documents):
    app.include_router(module.router)

@app.get('/')
def home():
    return FileResponse(ROOT / 'static/index.html')

@app.get('/health')
def health():
    return {'status': 'ok'}
