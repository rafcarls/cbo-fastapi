from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import ORJSONResponse
from contextlib import asynccontextmanager

from app.routers import cbo_router
from app.services.cbo_service import load_data


@asynccontextmanager
async def lifespan(app: FastAPI):
    load_data()
    yield


def create_app() -> FastAPI:
    app = FastAPI(
        title="CBO API",
        description="API para consulta de Códigos Brasileiros de Ocupação (CBO).",
        version="1.0.0",
        contact={
            "name": "Rafael Carls",
            "email": "carls.rafael@gmail.com",
        },
        default_response_class=ORJSONResponse,
        lifespan=lifespan,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=False,
        allow_methods=["GET"],
        allow_headers=["*"],
    )

    app.include_router(cbo_router.router)

    return app


app = create_app()