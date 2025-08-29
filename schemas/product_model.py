from typing import Optional
from pydantic import BaseModel, field_validator


class Product(BaseModel):
    id:int
    name:str
    description:Optional[str]=None
    price:float
    quantity:int

    @field_validator('price')
    def price_must_be_positive(cls, value):
        if value <= 0:
            raise ValueError('Price must be positive')
        return value

    @field_validator('quantity')
    def quantity_must_be_positive(cls,value):
        if value<=0:
            raise ValueError('Quantity must be positive')
        return value

    class Config:
        from_attributes = True
