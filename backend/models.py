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

    warranties = relationship("Warranty", back_populates="product")

class Warranty(Base):
    __tablename__ = "warranties"

    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"))
    serial_number = Column(String, unique=True, index=True)
    purchase_date = Column(Date)
    customer_contact = Column(String)

    product = relationship("Product", back_populates="warranties")

    @property
    def expiration_date(self):
        return self.purchase_date + timedelta(days=self.product.warranty_months * 30)

    @property
    def is_active(self):
        return self.expiration_date >= date.today()
