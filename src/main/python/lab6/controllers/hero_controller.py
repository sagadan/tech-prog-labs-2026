from fastapi import APIRouter, Depends, HTTPException, status
from .. import schemas
from ..api_service import GameApiService

router = APIRouter(prefix="/api/v1", tags=["Game API"])

def get_service():
    pass

@router.get("/hero-classes")
def get_hero_classes(service: GameApiService = Depends(get_service)):
    return service.get_hero_classes()

@router.get("/locations")
def get_locations(service: GameApiService = Depends(get_service)):
    return service.get_locations()

@router.get("/tactics")
def get_tactics(service: GameApiService = Depends(get_service)):
    return service.get_tactics()

@router.get("/shop/items", response_model=list[schemas.ItemResponse])
def get_shop(service: GameApiService = Depends(get_service)):
    return service.get_shop()

@router.get("/heroes", response_model=list[schemas.HeroResponse])
def get_heroes(service: GameApiService = Depends(get_service)):
    return service.get_heroes()

@router.get("/heroes/{hero_name}", response_model=schemas.HeroResponse)
def get_hero(hero_name: str, service: GameApiService = Depends(get_service)):
    try:
        return service.get_hero(hero_name)
    except Exception as e:
        raise HTTPException(status_code=404, detail={"code": "HERO_NOT_FOUND", "message": str(e)})

@router.post("/heroes", response_model=schemas.HeroResponse, status_code=status.HTTP_201_CREATED)
def create_hero(req: schemas.CreateHeroRequest, service: GameApiService = Depends(get_service)):
    try:
        return service.create_hero(req)
    except Exception as e:
        raise HTTPException(status_code=409, detail={"code": "HERO_NAME_TAKEN", "message": str(e)})

@router.post("/heroes/{hero_name}/purchases")
def buy_item(hero_name: str, req: schemas.PurchaseRequest, service: GameApiService = Depends(get_service)):
    try:
        return service.buy(hero_name, req)
    except Exception as e:
        raise HTTPException(status_code=409, detail={"code": "INSUFFICIENT_GOLD", "message": str(e)})

@router.post("/heroes/{hero_name}/sales")
def sell_item(hero_name: str, req: schemas.InventoryRequest, service: GameApiService = Depends(get_service)):
    try:
        return service.sell(hero_name, req)
    except Exception as e:
        raise HTTPException(status_code=400, detail={"code": "INVALID_INDEX", "message": str(e)})

@router.post("/heroes/{hero_name}/equipment-changes")
def equip_item(hero_name: str, req: schemas.InventoryRequest, service: GameApiService = Depends(get_service)):
    try:
        return service.equip(hero_name, req)
    except Exception as e:
        raise HTTPException(status_code=400, detail={"code": "INVALID_INDEX", "message": str(e)})

@router.post("/heroes/{hero_name}/expeditions")
def explore(hero_name: str, req: schemas.ExpeditionRequest, service: GameApiService = Depends(get_service)):
    try:
        return service.explore(hero_name, req)
    except Exception as e:
        raise HTTPException(status_code=400, detail={"code": "BAD_REQUEST", "message": str(e)})

@router.get("/heroes/{hero_name}/expeditions")
def get_journal(hero_name: str, service: GameApiService = Depends(get_service)):
    try:
        return service.get_journal(hero_name)
    except Exception as e:
        raise HTTPException(status_code=404, detail={"code": "HERO_NOT_FOUND", "message": str(e)})