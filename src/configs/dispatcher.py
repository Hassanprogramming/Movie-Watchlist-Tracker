from contextlib import asynccontextmanager

from fastapi import FastAPI
from src.common.exceptions.base import AppException
from src.common.exceptions.handlers import app_exception_handler
from fastapi.middleware.cors import CORSMiddleware

from src.configs.router_loader import load_routers
from src.configs.runtime_config import get_runtime_config


config = get_runtime_config()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application lifecycle manager.
    """

    print("🚀 Application startup...")

    # Initialize resources here later:
    # DB
    # Redis
    # Kafka
    # Scheduler
    # etc.

    yield

    print("🛑 Application shutdown...")


def create_app() -> FastAPI:

    app = FastAPI(
        title=config.APP_NAME,
        version=config.APP_VERSION,
        debug=config.DEBUG,
        lifespan=lifespan
    )

    # =====================================
    # global exception handler
    # =====================================
    app.add_exception_handler(AppException, app_exception_handler)
    
    # =====================================
    # Middleware
    # =====================================

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # =====================================
    # Health Check
    # =====================================

    @app.get("/health")
    async def health_check():
        return {
            "status": "ok",
            "environment": config.APP_ENV
        }

    # =====================================
    # Auto Load Routers
    # =====================================

    load_routers(app)

    return app