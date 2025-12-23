import time

import uvicorn
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware

from zass.api.routers import animal
from zass.services.settings import get_settings

app = FastAPI()

origins = [origin.strip() for origin in get_settings().allowed_origins.split(',')]

app.add_middleware(GZipMiddleware, minimum_size=1000) # type: ignore
app.add_middleware(
    CORSMiddleware,  # type: ignore
    allow_credentials=True,
    allow_origins=origins,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time.perf_counter()
    response = await call_next(request)
    process_time = time.perf_counter() - start_time
    response.headers["X-Process-Time"] = str(process_time)
    return response


app.include_router(animal.router)


def main():
    uvicorn.run(
        "zass.core.main:app",
        host=get_settings().bind,
        port=get_settings().port,
        reload=True,
    )
