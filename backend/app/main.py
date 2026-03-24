from fastapi import FastAPI

from app.router import api_router

app = FastAPI(title="Logit API", version="1.0.0")
app.include_router(api_router)
