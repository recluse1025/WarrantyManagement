from pydantic import BaseModel, ConfigDict
from datetime import date
from typing import List, Optional

class ProductBase(BaseModel):
    name: str
    model: str
    warranty_months: int
    image_url: Optional[str] = None

class ProductCreate(ProductBase):
    pass

class Product(ProductBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class ConsumerBase(BaseModel):
    username: str
    email: str
    phone: str

class ConsumerCreate(ConsumerBase):
    password: str

class Consumer(ConsumerBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class WarrantyBase(BaseModel):
    product_id: int
    owner: str
    serial_number: str
    purchase_date: date
    email: str
    phone: str
    invoice_number: Optional[str] = None
    invoice_file_path: Optional[str] = None
    warranty_months: Optional[int] = None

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
