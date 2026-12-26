from pathlib import Path
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from .api_service import GameApiService
from .entity.database import open_database
from .entity.sqlalchemy_hero_repository import SqlAlchemyHeroRepository
from ..lab3.game.game_facade import GameFacade
from ..lab3.item.default_catalog import create_default_catalog
from ..lab3.core.game_errors import (
    HeroNotFoundError,
    HeroAlreadyExistsError,
    InsufficientGoldError,
)
from .controllers import hero_controller

catalog = create_default_catalog()

engine = open_database("sqlite:///saves/heroes.sqlite", echo=True)

repository = SqlAlchemyHeroRepository(engine, catalog)

facade = GameFacade(catalog, repository)

api_service = GameApiService(facade)

app = FastAPI(
    title="Game REST API",
    description="API для нашей текстовой игры (Лаба 7 — SQLAlchemy)",
    version="1.0.0",
    docs_url="/docs",
)

app.dependency_overrides[hero_controller.get_service] = lambda: api_service

@app.exception_handler(HeroNotFoundError)
async def hero_not_found_handler(request: Request, exc: HeroNotFoundError):
    return JSONResponse(
        status_code=404,
        content={"code": "HERO_NOT_FOUND", "message": str(exc)},
    )


@app.exception_handler(HeroAlreadyExistsError)
async def hero_exists_handler(request: Request, exc: HeroAlreadyExistsError):
    return JSONResponse(
        status_code=409,
        content={"code": "HERO_NAME_TAKEN", "message": str(exc)},
    )


@app.exception_handler(InsufficientGoldError)
async def insufficient_gold_handler(request: Request, exc: InsufficientGoldError):
    return JSONResponse(
        status_code=409,
        content={"code": "INSUFFICIENT_GOLD", "message": str(exc)},
    )


app.include_router(hero_controller.router)