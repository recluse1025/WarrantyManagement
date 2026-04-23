from pydantic import BaseModel, ConfigDict
from datetime import date
from typing import List, Optional

class ProductBase(BaseModel):
    name: str
    model: str
    warranty_months: int

class ProductCreate(ProductBase):
    pass

class Product(ProductBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class WarrantyBase(BaseModel):
    product_id: int
    serial_number: str
    purchase_date: date
    customer_contact: str

class WarrantyCreate(WarrantyBase):
    pass

class Warranty(WarrantyBase):
    id: int
    expiration_date: date
    is_active: bool
    model_config = ConfigDict(from_attributes=True)

class ProductWithWarranties(Product):
    warranties: List[Warranty] = []
    model_config = ConfigDict(from_attributes=True)
