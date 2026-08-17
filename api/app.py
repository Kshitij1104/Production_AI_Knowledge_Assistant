from fastapi import FastAPI

from api.routes import router
from api.schemas import HealthResponse


app = FastAPI(
    title="Production AI Knowledge Assistant",
    description="Enterprise AI Knowledge Assistant with RAG, LangGraph and MCP",
    version="1.0.0"
)


app.include_router(
    router,
    prefix="/api"
)


@app.get(
    "/",
    response_model=HealthResponse
)
def root():

    return HealthResponse(
        status="running",
        service="Production AI Knowledge Assistant",
        version="1.0.0"
    )


@app.get(
    "/health",
    response_model=HealthResponse
)
def health():

    return HealthResponse(
        status="healthy",
        service="Production AI Knowledge Assistant",
        version="1.0.0"
    )