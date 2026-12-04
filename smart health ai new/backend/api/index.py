import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi import Request
from app.main import app

@app.get("/healthz")
def healthz_direct():
    return {"status": "ok", "from": "index"}

@app.get("/api/v1/healthz")
def healthz_v1_direct():
    return {"status": "ok", "from": "index-v1"}

@app.get("/debug")
def debug(request: Request):
    return {"path": request.url.path, "scope_path": request.scope.get("path"), "root": request.scope.get("root_path")}

@app.middleware("http")
async def strip_prefix(request, call_next):
    path = request.scope["path"]
    prefix = "/api/index.py"
    if path.startswith(prefix):
        new_path = path[len(prefix):] or "/"
        request.scope["path"] = new_path
        request.scope["raw_path"] = new_path.encode()
    request.scope["root_path"] = ""
    return await call_next(request)
