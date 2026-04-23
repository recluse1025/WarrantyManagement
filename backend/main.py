from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from . import models, schemas
from .database import engine, get_db

app = FastAPI(title="Warranty Management System API")

# Create database tables
models.Base.metadata.create_all(bind=engine)

@app.get("/")
def read_root():
    return {"message": "Welcome to Warranty Management System"}

# 3.1 Product CRUD
@app.post("/products/", response_model=schemas.Product)
def create_product(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    db_product = models.Product(**product.model_dump())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

@app.get("/products/", response_model=List[schemas.ProductWithWarranties])
def read_products(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    products = db.query(models.Product).offset(skip).limit(limit).all()
    return products

@app.get("/products/{product_id}", response_model=schemas.ProductWithWarranties)
def read_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(models.Product).filter(models.Product.id == product_id).first()
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@app.put("/products/{product_id}", response_model=schemas.Product)
def update_product(product_id: int, product_update: schemas.ProductCreate, db: Session = Depends(get_db)):
    db_product = db.query(models.Product).filter(models.Product.id == product_id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    db_product.name = product_update.name
    db_product.model = product_update.model
    db_product.warranty_months = product_update.warranty_months
    
    db.commit()
    db.refresh(db_product)
    return db_product

@app.delete("/products/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    db_product = db.query(models.Product).filter(models.Product.id == product_id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
        
    # Check if there are associated warranties
    warranties = db.query(models.Warranty).filter(models.Warranty.product_id == product_id).first()
    if warranties:
        raise HTTPException(status_code=400, detail="無法刪除已有保固紀錄的產品")
        
    db.delete(db_product)
    db.commit()
    return {"message": "Product deleted successfully"}

# 3.2 Warranty Registration
@app.post("/warranties/", response_model=schemas.Warranty)
def create_warranty(warranty: schemas.WarrantyCreate, db: Session = Depends(get_db)):
    # Check if product exists
    product = db.query(models.Product).filter(models.Product.id == warranty.product_id).first()
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    
    # Check if serial number already exists
    existing = db.query(models.Warranty).filter(models.Warranty.serial_number == warranty.serial_number).first()
    if existing:
        raise HTTPException(status_code=400, detail="Serial number already registered")
        
    db_warranty = models.Warranty(**warranty.model_dump())
    db.add(db_warranty)
    db.commit()
    db.refresh(db_warranty)
    return db_warranty

# 3.3 Warranty Lookup
@app.get("/warranties/{serial_number}", response_model=schemas.Warranty)
def lookup_warranty(serial_number: str, db: Session = Depends(get_db)):
    warranty = db.query(models.Warranty).filter(models.Warranty.serial_number == serial_number).first()
    if warranty is None:
        raise HTTPException(status_code=404, detail="Warranty not found")
    return warranty
