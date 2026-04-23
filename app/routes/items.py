from fastapi import APIRouter, status

from app.controllers import items as ctrl
from app.schemas import ItemCreate, ItemResponse, ItemUpdate

router = APIRouter()


@router.get("/", response_model=list[ItemResponse])
def list_items():
    return ctrl.get_all()


@router.get("/{item_id}", response_model=ItemResponse)
def get_item(item_id: int):
    return ctrl.get_one(item_id)


@router.post("/", response_model=ItemResponse, status_code=status.HTTP_201_CREATED)
def create_item(payload: ItemCreate):
    return ctrl.create(payload)


@router.put("/{item_id}", response_model=ItemResponse)
def update_item(item_id: int, payload: ItemUpdate):
    return ctrl.update(item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: int):
    ctrl.delete(item_id)
