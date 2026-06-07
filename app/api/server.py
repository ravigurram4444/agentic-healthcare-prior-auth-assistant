from fastapi import FastAPI

from app.api.routes import router


app = FastAPI(
    title="Agentic AI Prior Authorization Assistant",
    description="Healthcare GenAI assistant for prior authorization and medical coding",
    version="1.0.0"
)


app.include_router(router)


@app.get("/")
def root():
    return {
        "message": "Agentic AI Prior Authorization & Medical Coding Assistant API is running"
    }