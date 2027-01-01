from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI(
    title="axiom-console-146",
    description="AI/ML developer tools - from vibe coding to agentic engineering",
    version="0.1.0",
)


@app.get("/health", include_in_schema=False)
async def health() -> JSONResponse:
    """Health check endpoint."""
    return JSONResponse(content={"status": "ok", "service": "axiom-console-146"}, status_code=200)


@app.get("/", include_in_schema=False)
async def root() -> JSONResponse:
    """Root endpoint returning service info."""
    return JSONResponse(
        content={
            "service": "axiom-console-146",
            "version": "0.1.0",
            "status": "running",
        },
        status_code=200,
    )

@app.get("/status", include_in_schema=False)
async def status() -> JSONResponse:
    """Service status endpoint returning detailed health and configuration."""
    return JSONResponse(
        content={
            "status": "ok",
            "service": "axiom-console-146",
            "version": "0.1.0",
            "features": ["health-check", "root-endpoint"],
        },
        status_code=200,
    )
