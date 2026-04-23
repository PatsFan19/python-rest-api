from fastapi import HTTPException

from app.schemas import ItemCreate, ItemResponse, ItemUpdate

# In-memory store — replace with a real DB (SQLAlchemy, SQLModel, etc.)
_store: dict[int, dict] = {
    1: {"id": 1, "name": "Widget A", "price": 9.99,  "description": "A classic widget"},
    2: {"id": 2, "name": "Widget B", "price": 19.99, "description": "A premium widget"},
}
_next_id = 3


def get_all() -> list[ItemResponse]:
    return [ItemResponse(**item) for item in _store.values()]


def get_one(item_id: int) -> ItemResponse:
    item = _store.get(item_id)
    if not item:
        raise HTTPException(status_code=404, detail=f"Item {item_id} not found")
    return ItemResponse(**item)


def create(payload: ItemCreate) -> ItemResponse:
    global _next_id
    item = {"id": _next_id, **payload.model_dump()}
    _store[_next_id] = item
    _next_id += 1
    return ItemResponse(**item)


def update(item_id: int, payload: ItemUpdate) -> ItemResponse:
    item = _store.get(item_id)
    if not item:
        raise HTTPException(status_code=404, detail=f"Item {item_id} not found")
    updates = payload.model_dump(exclude_unset=True)
    item.update(updates)
    return ItemResponse(**item)


def delete(item_id: int) -> None:
    if item_id not in _store:
        raise HTTPException(status_code=404, detail=f"Item {item_id} not found")
    del _store[item_id]
