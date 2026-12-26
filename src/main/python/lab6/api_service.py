from ..lab3.game.game_facade import GameFacade
from ..lab3.item.item import Item
from ..lab3.hero.hero import Hero
from ..lab3.item.weapon import Weapon
from ..lab3.item.armor import Armor
from . import schemas

class GameApiService:
    def __init__(self, facade: GameFacade):
        self._facade = facade

    def _to_item_dto(self, item: Item | None) -> schemas.ItemResponse | None:
        if item is None:
            return None
        dto = schemas.ItemResponse(
            code=item.code, name=item.name,
            type="weapon" if isinstance(item, Weapon) else "armor",
            description=item.description,
            price=item.price,
            sell_price=self._facade.sell_price(item),
        )
        if isinstance(item, Weapon):
            dto.damage = item.damage
            if hasattr(item, "min_damage"): dto.min_damage = item.min_damage
            if hasattr(item, "max_damage"): dto.max_damage = item.max_damage
            if hasattr(item, "critical_chance"): dto.critical_chance = item.critical_chance
        if isinstance(item, Armor):
            dto.defense = item.defense
        dto.enchantments = [
            {"code": e.code, "name": e.name, "bonus_damage": e.bonus_damage,
             "bonus_defense": e.bonus_defense, "bonus_price": e.bonus_price}
            for e in item.enchantments
        ]
        return dto

    def _to_hero_dto(self, hero: Hero) -> schemas.HeroResponse:
        hc = hero.hero_class
        return schemas.HeroResponse(
            name=hero.name,
            hero_class_code=hero.code,
            hero_class_name=hc.display_name,
            level=hero.level,
            level_damage_bonus=(hero.level - 1) * 3,
            evasion=hc.evasion(hero.level),
            barrier=hc.barrier(hero.level),
            health=hero.health,
            max_health=hero.max_health,
            experience=hero.experience,
            experience_to_next_level=hero.experience_to_next_level,
            gold=hero.gold,
            weapon=self._to_item_dto(hero.weapon),
            armor=self._to_item_dto(hero.armor),
            inventory=[{"inventory_index": i, "item": self._to_item_dto(it)} for i, it in enumerate(hero.inventory)],
            achievements=[{"code": a.code, "name": a.display_name, "description": a.description} for a in hero.achievements],
        )

    def get_hero_classes(self):
        return [
            {"code": hc.code, "name": hc.display_name, "base_health": hc.base_health,
             "evasion": hc.evasion(1), "barrier": hc.barrier(1),
             "starter_kit": [self._to_item_dto(hc.starter_kit(self._facade._catalog).create_weapon()),
                             self._to_item_dto(hc.starter_kit(self._facade._catalog).create_armor())]}
            for hc in self._facade.hero_classes
        ]

    def get_locations(self):
        return [{"code": loc.code, "name": loc.display_name, "recommended_level": loc.recommended_level}
                for loc in self._facade.locations]

    def get_tactics(self):
        return [{"code": t.code, "name": t.display_name, "description": t.description}
                for t in self._facade.tactics]

    def get_shop(self):
        return [self._to_item_dto(item) for item in self._facade.showcase]

    def get_heroes(self):
        return [self._to_hero_dto(h) for h in self._facade.heroes]

    def get_hero(self, name: str):
        return self._to_hero_dto(self._facade.get_hero(name))

    def create_hero(self, req: schemas.CreateHeroRequest):
        hero = self._facade.create_hero(req.name, req.hero_class_code)
        return self._to_hero_dto(hero)

    def buy(self, name: str, req: schemas.PurchaseRequest):
        hero = self._facade.get_hero(name)
        item = self._facade.buy(name, req.item_code)
        return {"item": self._to_item_dto(item), "gold_change": -item.price,
                "hero": self._to_hero_dto(hero)}

    def sell(self, name: str, req: schemas.InventoryRequest):
        hero = self._facade.get_hero(name)
        price = self._facade.sell(name, req.inventory_index)
        return {"gold_change": price, "hero": self._to_hero_dto(hero)}

    def equip(self, name: str, req: schemas.InventoryRequest):
        hero = self._facade.get_hero(name)
        item = self._facade.equip(name, req.inventory_index)
        return {"item": self._to_item_dto(item), "hero": self._to_hero_dto(hero)}

    def explore(self, name: str, req: schemas.ExpeditionRequest):
        report = self._facade.explore(name, req.location_code, req.tactic_code)
        hero = self._facade.get_hero(name)
        return {"expedition": report, "hero": self._to_hero_dto(hero)}

    def get_journal(self, name: str):
        self._facade.get_hero(name)
        return self._facade.get_journal(name)