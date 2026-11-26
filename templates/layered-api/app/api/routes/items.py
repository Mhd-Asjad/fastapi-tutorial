from fastapi import APIRouter, Depends, HTTPException

from app.repositories.items import ItemRepository
from app.schemas.items import ItemCreate, ItemOut
from app.services.items import ItemService

router = APIRouter()
_repo = ItemRepository()


def get_service() -> ItemService:
    return ItemService(_repo)


@router.get("", response_model=list[ItemOut])
async def list_items(svc: ItemService = Depends(get_service)) -> list[ItemOut]:
    return await svc.list()


@router.post("", response_model=ItemOut, status_code=201)
async def create_item(
    payload: ItemCreate,
    svc: ItemService = Depends(get_service),
) -> ItemOut:
    try:
        return await svc.create(payload)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
