from fastapi import FastAPI

from backend.api.routers import health

app = FastAPI(title="Cloud Accounting SaaS", version="0.1.0")
app.include_router(health.router, prefix="/api")


@app.get("/")
def root() -> dict[str, str]:
    return {"status": "ok", "service": "cloud-accounting"}
