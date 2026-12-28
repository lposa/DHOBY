import logging

import httpx
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

logger = logging.getLogger("uvicorn.error")


async def handle_timeout(request: Request, error: httpx.TimeoutException) -> JSONResponse:
    logger.error("Dependent service timed out: %r", error)
    return JSONResponse(
        status_code=504,
        content={"detail": "A service we depend on took too long to answer."},
    )


async def handle_service_error(request: Request, error: httpx.HTTPError) -> JSONResponse:
    logger.error("Dependent service failed: %r", error)
    return JSONResponse(
        status_code=502,
        content={"detail": "A service we depend on returned an error."},
    )


def add_error_handlers(app: FastAPI) -> None:
    app.add_exception_handler(httpx.TimeoutException, handle_timeout)
    app.add_exception_handler(httpx.HTTPError, handle_service_error)