from fastapi import (
    FastAPI,
    Request
)
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from prometheus_fastapi_instrumentator import Instrumentator

from config import Settings
from routers import (
    enrolled_router,
    application_router
)

STATISTIC_API_V1_PREFIX = "/statistic/api/v1"

settings = Settings()
app = FastAPI()

app.include_router(
    prefix=STATISTIC_API_V1_PREFIX,
    router=enrolled_router
)

app.include_router(
    prefix=STATISTIC_API_V1_PREFIX,
    router=application_router
)

Instrumentator().instrument(app).expose(
    app,
    endpoint="/statistic/metrics",
    include_in_schema=False,
    tags=["monitoring"],
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.middleware("http")
async def auth_token_request(request: Request, call_next):
    if request.method == "OPTIONS":
        return await call_next(request)

    if request.headers.get("X-Stats-Token") != settings.stats_token and STATISTIC_API_V1_PREFIX in str(request.url):
        return JSONResponse(
            status_code=401,
            content={
                "detail": "Invalid token"
            }
        )

    response = await call_next(request)
    return response
