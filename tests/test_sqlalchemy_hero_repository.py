from src.main.python.lab6.entity.database import open_database
from src.main.python.lab6.entity.sqlalchemy_hero_repository import SqlAlchemyHeroRepository
from src.main.python.lab3.hero.hero import Hero
from src.main.python.lab3.hero.hero_class import HeroClass
from src.main.python.lab3.item.default_catalog import create_default_catalog, APPRENTICE_STAFF, LINEN_ROBE
from src.main.python.lab3.progress.achievement import Achievement


def test_saves_and_loads_hero():
    catalog = create_default_catalog()
    engine = open_database("sqlite:///:memory:", echo=False)
    repository = SqlAlchemyHeroRepository(engine, catalog)

    mage = HeroClass.MAGE
    hero = (
        Hero.Builder()
        .set_name("Лина")
        .set_hero_class(mage)
        .set_starter_kit(mage.starter_kit(catalog))
        .set_gold(17)
        .set_achievements([Achievement.FIRST_BLOOD])
        .build()
    )

    repository.save(hero)

    loaded = repository.find_by_name("Лина")
    assert loaded is not None
    assert loaded.name == "Лина"
    assert loaded.hero_class == HeroClass.MAGE
    assert loaded.gold == 17
    assert loaded.weapon.code == APPRENTICE_STAFF
    assert loaded.armor.code == LINEN_ROBE
    assert Achievement.FIRST_BLOOD in loaded.achievements


def test_find_all_returns_all_saved_heroes():
    catalog = create_default_catalog()
    engine = open_database("sqlite:///:memory:", echo=False)
    repository = SqlAlchemyHeroRepository(engine, catalog)

    warrior = HeroClass.WARRIOR
    hero1 = (
        Hero.Builder()
        .set_name("Артур")
        .set_hero_class(warrior)
        .set_starter_kit(warrior.starter_kit(catalog))
        .build()
    )
    hero2 = (
        Hero.Builder()
        .set_name("Лина")
        .set_hero_class(HeroClass.RANGER)
        .set_starter_kit(HeroClass.RANGER.starter_kit(catalog))
        .build()
    )

    repository.save(hero1)
    repository.save(hero2)

    all_heroes = repository.find_all()
    assert len(all_heroes) == 2
    names = {h.name for h in all_heroes}
    assert names == {"Артур", "Лина"}