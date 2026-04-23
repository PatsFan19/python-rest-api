from pydantic import BaseModel, Field


class ItemBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100, examples=["Widget A"])
    price: float = Field(..., gt=0, examples=[9.99])
    description: str | None = Field(default=None, examples=["A great widget"])


class ItemCreate(ItemBase):
    pass


class ItemUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    price: float | None = Field(default=None, gt=0)
    description: str | None = None


class ItemResponse(ItemBase):
    id: int

    model_config = {"from_attributes": True}
