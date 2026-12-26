from pydantic import BaseModel, Field
from typing import List

class CreateHeroRequest(BaseModel):
    name: str = Field(..., min_length=1, max_length=20)
    hero_class_code: str = Field(..., alias="heroClassCode")

    class Config:
        populate_by_name = True

class PurchaseRequest(BaseModel):
    item_code: str = Field(..., alias="itemCode")

    class Config:
        populate_by_name = True

class InventoryRequest(BaseModel):
    inventory_index: int = Field(..., ge=0, alias="inventoryIndex")

    class Config:
        populate_by_name = True

class ExpeditionRequest(BaseModel):
    location_code: str = Field(..., alias="locationCode")
    tactic_code: str = Field(..., alias="tacticCode")

    class Config:
        populate_by_name = True

class EnchantmentResponse(BaseModel):
    code: str
    name: str
    bonus_damage: int = Field(..., alias="bonusDamage")
    bonus_defense: float = Field(..., alias="bonusDefense")
    bonus_price: int = Field(..., alias="bonusPrice")

    class Config:
        populate_by_name = True

class ItemResponse(BaseModel):
    code: str
    name: str
    type: str
    description: str
    price: int
    sell_price: int = Field(..., alias="sellPrice")
    damage: int | None = None
    min_damage: int | None = Field(None, alias="minDamage")
    max_damage: int | None = Field(None, alias="maxDamage")
    critical_chance: float | None = Field(None, alias="criticalChance")
    defense: float | None = None
    enchantments: List[EnchantmentResponse] = []

    class Config:
        populate_by_name = True

class InventoryEntryResponse(BaseModel):
    inventory_index: int = Field(..., alias="inventoryIndex")
    item: ItemResponse

    class Config:
        populate_by_name = True

class AchievementResponse(BaseModel):
    code: str
    name: str
    description: str

class HeroResponse(BaseModel):
    name: str
    hero_class_code: str = Field(..., alias="heroClassCode")
    hero_class_name: str = Field(..., alias="heroClassName")
    level: int
    level_damage_bonus: int = Field(..., alias="levelDamageBonus")
    evasion: float
    barrier: int
    health: int
    max_health: int = Field(..., alias="maxHealth")
    experience: int
    experience_to_next_level: int = Field(..., alias="experienceToNextLevel")
    gold: int
    weapon: ItemResponse | None
    armor: ItemResponse | None
    inventory: List[InventoryEntryResponse]
    achievements: List[AchievementResponse]

    class Config:
        populate_by_name = True

class HeroClassResponse(BaseModel):
    code: str
    name: str
    base_health: int = Field(..., alias="baseHealth")
    evasion: float
    barrier: int
    starter_kit: List[ItemResponse] = Field(..., alias="starterKit")

    class Config:
        populate_by_name = True

class LocationResponse(BaseModel):
    code: str
    name: str
    recommended_level: int = Field(..., alias="recommendedLevel")

    class Config:
        populate_by_name = True

class TacticResponse(BaseModel):
    code: str
    name: str
    description: str

class TradeResponse(BaseModel):
    item: ItemResponse
    gold_change: int = Field(..., alias="goldChange")
    hero: HeroResponse

    class Config:
        populate_by_name = True

class EquipmentChangeResponse(BaseModel):
    item: ItemResponse
    hero: HeroResponse

class ExpeditionResponse(BaseModel):
    seed: str
    location_code: str = Field(..., alias="locationCode")
    tactic_code: str = Field(..., alias="tacticCode")
    battle: dict
    rewards: dict

    class Config:
        populate_by_name = True

class ExpeditionResultResponse(BaseModel):
    expedition: ExpeditionResponse
    hero: HeroResponse