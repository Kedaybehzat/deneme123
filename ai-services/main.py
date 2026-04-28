from fastapi import FastAPI
from app.api.analyze import router as analyze_router

app = FastAPI(
    title="AI Document Ingestion & Parsing Service",
    version="3.1.0",
    description="Document ingestion, parsing, cleaning and language detection pipeline.",
)

app.include_router(analyze_router, prefix="/api/v1")


@app.get("/health")
def health():
    return {"status": "ok"}
