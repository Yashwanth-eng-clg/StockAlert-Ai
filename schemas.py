
from pydantic import BaseModel, Field
from datetime import date


class MedicineCreate(BaseModel):
    name: str = Field(min_length=2, max_length=150)
    category: str = Field(min_length=2, max_length=100)
    manufacturer: str | None = None
    quantity: int = Field(default=0, ge=0)
    minimum_stock: int = Field(default=10, ge=0)
    unit_price: float = Field(default=0, ge=0)
    expiry_date: date | None = None


class MedicineUpdate(BaseModel):
    name: str | None = None
    category: str | None = None
    manufacturer: str | None = None
    quantity: int | None = Field(default=None, ge=0)
    minimum_stock: int | None = Field(default=None, ge=0)
    unit_price: float | None = Field(default=None, ge=0)
    expiry_date: date | None = None
