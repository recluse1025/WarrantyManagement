from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base
from datetime import date, timedelta

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    model = Column(String, index=True)
    warranty_months = Column(Integer)
    image_url = Column(String, nullable=True)

    warranties = relationship("Warranty", back_populates="product")

class Consumer(Base):
    __tablename__ = "consumers"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    password = Column(String)
    email = Column(String)
    phone = Column(String)

class Warranty(Base):
    __tablename__ = "warranties"

    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"))
    owner = Column(String, index=True)
    serial_number = Column(String, unique=True, index=True)
    purchase_date = Column(Date)
    email = Column(String)
    phone = Column(String)
    invoice_number = Column(String, nullable=True)
    invoice_file_path = Column(String, nullable=True)
    warranty_months = Column(Integer, nullable=True)

    product = relationship("Product", back_populates="warranties")

    @property
    def expiration_date(self):
        months = self.warranty_months if self.warranty_months is not None else self.product.warranty_months
        return self.purchase_date + timedelta(days=months * 30)

    @property
    def is_active(self):
        return self.expiration_date >= date.today()
