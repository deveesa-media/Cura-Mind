import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.main import app

@app.middleware("http")
async def strip_prefix(request, call_next):
    path = request.scope["path"]
    for prefix in ["/api/index.py", "/api"]:
        if path.startswith(prefix):
            new_path = path[len(prefix):] or "/"
            request.scope["path"] = new_path
            request.scope["raw_path"] = new_path.encode()
            break
    return await call_next(request)
