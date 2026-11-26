from app.repositories.items import ItemRepository
from app.schemas.items import ItemCreate, ItemOut


class ItemService:
    def __init__(self, repo: ItemRepository) -> None:
        self.repo = repo

    async def create(self, payload: ItemCreate) -> ItemOut:
        name = payload.name.strip()
        if not name:
            raise ValueError("name required")
        row = await self.repo.create(name, payload.description)
        return ItemOut.model_validate(row)

    async def list(self) -> list[ItemOut]:
        rows = await self.repo.list()
        return [ItemOut.model_validate(r) for r in rows]
