from fastapi import FastAPI
from backend.routes import user, superadmin  # ✅ works if backend is a package

app = FastAPI()

app.include_router(user.router)
app.include_router(superadmin.router)