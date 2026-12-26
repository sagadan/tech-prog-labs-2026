from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session, sessionmaker

from src.main.python.lab3.hero.hero import Hero
from src.main.python.lab3.item.item_catalog import ItemCatalog
from src.main.python.lab3.storage.hero_repository import HeroRepository

from .mapper import to_entity, to_hero
from .model import HeroEntity


class SqlAlchemyHeroRepository(HeroRepository):
    def __init__(self, engine, catalog: ItemCatalog) -> None:
        self._session_factory = sessionmaker(engine)
        self._catalog = catalog

    def find_by_name(self, name: str) -> Hero | None:
        with self._session_factory() as session:
            entity = session.scalar(select(HeroEntity).where(HeroEntity.name == name))
            if entity is None:
                return None
            return to_hero(entity, self._catalog)

    def find_all(self) -> list[Hero]:
        with self._session_factory() as session:
            entities = session.scalars(select(HeroEntity)).all()
            return [to_hero(entity, self._catalog) for entity in entities]

    def save(self, hero: Hero) -> None:
        with self._session_factory() as session:
            entity = session.scalar(select(HeroEntity).where(HeroEntity.name == hero.name))
            if entity is None:
                entity = HeroEntity()
            to_entity(hero, entity)
            session.add(entity)
            session.commit()