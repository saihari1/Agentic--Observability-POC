from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException
from starlette.middleware.cors import CORSMiddleware

from app.api.errors.http_error import http_error_handler
from app.api.errors.validation_error import http422_error_handler
from app.api.routes.api import router as api_router
from app.core.config import get_app_settings
from app.core.events import create_start_app_handler, create_stop_app_handler
from app.core.tracing.tracer import setup_tracing

import time
from loguru import logger
from fastapi import Request


def get_application() -> FastAPI:

    settings = get_app_settings()

    settings.configure_logging()

    application = FastAPI(**settings.fastapi_kwargs)

    @application.middleware("http")
    async def telemetry_logging(request: Request, call_next):

        start_time = time.time()

        try:
            response = await call_next(request)

            duration = time.time() - start_time

            logger.info({
                "event": "request_completed",
                "method": request.method,
                "path": request.url.path,
                "status_code": response.status_code,
                "duration_seconds": round(duration, 4)
            })

            return response

        except Exception as e:

            duration = time.time() - start_time

            logger.exception({
                "event": "request_failed",
                "method": request.method,
                "path": request.url.path,
                "duration_seconds": round(duration, 4),
                "error": str(e)
            })

            raise

    setup_tracing(application)

    application.add_middleware(
        CORSMiddleware,
        allow_origins=settings.allowed_hosts,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    application.add_event_handler(
        "startup",
        create_start_app_handler(application, settings),
    )

    application.add_event_handler(
        "shutdown",
        create_stop_app_handler(application),
    )

    application.add_exception_handler(
        HTTPException,
        http_error_handler,
    )

    application.add_exception_handler(
        RequestValidationError,
        http422_error_handler,
    )

    application.include_router(
        api_router,
        prefix=settings.api_prefix,
    )

    return application


app = get_application()
