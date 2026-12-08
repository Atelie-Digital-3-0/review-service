from fastapi import FastAPI
from src.summary.routes import router

app = FastAPI()
app.include_router(router=router, prefix="/api/v1")


@app.get("/healthz", include_in_schema=False)
async def healthz() -> dict[str, str]:
    return {"status": "ok"}
