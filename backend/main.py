import os
import shutil
from fastapi import FastAPI, Depends, HTTPException, UploadFile, File
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from typing import List
from . import models, schemas
from .database import engine, get_db
from datetime import datetime

os.makedirs("backend/uploads/invoices", exist_ok=True)

app = FastAPI(title="Warranty Management System API")

# Mount static files for invoices
app.mount("/uploads", StaticFiles(directory="backend/uploads"), name="uploads")

# Create database tables
models.Base.metadata.create_all(bind=engine)

@app.get("/")
def read_root():
    return {"message": "Welcome to Warranty Management System"}

# --- Consumer Endpoints ---
@app.post("/consumers/", response_model=schemas.Consumer)
def create_consumer(consumer: schemas.ConsumerCreate, db: Session = Depends(get_db)):
    db_consumer = db.query(models.Consumer).filter(models.Consumer.username == consumer.username).first()
    if db_consumer:
        raise HTTPException(status_code=400, detail="Username already registered")
    db_consumer = models.Consumer(**consumer.model_dump())
    db.add(db_consumer)
    db.commit()
    db.refresh(db_consumer)
    return db_consumer

@app.get("/consumers/", response_model=List[schemas.Consumer])
def read_consumers(db: Session = Depends(get_db)):
    return db.query(models.Consumer).all()

@app.get("/consumers/{username}", response_model=schemas.Consumer)
def get_consumer(username: str, db: Session = Depends(get_db)):
    consumer = db.query(models.Consumer).filter(models.Consumer.username == username).first()
    if not consumer:
        raise HTTPException(status_code=404, detail="Consumer not found")
    return consumer

@app.post("/consumers/login")
def login_consumer(credentials: dict, db: Session = Depends(get_db)):
    username = credentials.get("username")
    password = credentials.get("password")
    consumer = db.query(models.Consumer).filter(models.Consumer.username == username).first()
    if not consumer or consumer.password != password:
        raise HTTPException(status_code=401, detail="Invalid username or password")
    return {"message": "Login successful", "username": consumer.username}

@app.put("/consumers/{username}", response_model=schemas.Consumer)
def update_consumer(username: str, update_data: schemas.ConsumerCreate, db: Session = Depends(get_db)):
    consumer = db.query(models.Consumer).filter(models.Consumer.username == username).first()
    if not consumer:
        raise HTTPException(status_code=404, detail="Consumer not found")
    consumer.email = update_data.email
    consumer.phone = update_data.phone
    if update_data.password:
        consumer.password = update_data.password
    db.commit()
    db.refresh(consumer)
    return consumer

@app.delete("/consumers/{username}")
def delete_consumer(username: str, db: Session = Depends(get_db)):
    consumer = db.query(models.Consumer).filter(models.Consumer.username == username).first()
    if not consumer:
        raise HTTPException(status_code=404, detail="Consumer not found")
    db.delete(consumer)
    db.commit()
    return {"message": "Consumer deleted successfully"}

# --- Product Endpoints ---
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
    db_product.image_url = product_update.image_url
    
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

# --- Warranty Endpoints ---
@app.post("/warranties/", response_model=schemas.Warranty)
def create_warranty(warranty: schemas.WarrantyCreate, db: Session = Depends(get_db)):
    product = db.query(models.Product).filter(models.Product.id == warranty.product_id).first()
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    
    existing = db.query(models.Warranty).filter(models.Warranty.serial_number == warranty.serial_number).first()
    if existing:
        raise HTTPException(status_code=400, detail="Serial number already registered")
        
    db_warranty = models.Warranty(**warranty.model_dump())
    db.add(db_warranty)
    db.commit()
    db.refresh(db_warranty)
    return db_warranty

@app.post("/upload/invoice")
def upload_invoice(file: UploadFile = File(...)):
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    filename = f"{timestamp}_{file.filename}"
    file_path = f"backend/uploads/invoices/{filename}"
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    return {"invoice_file_path": f"/uploads/invoices/{filename}"}

@app.get("/warranties/", response_model=List[schemas.Warranty])
def read_all_warranties(db: Session = Depends(get_db)):
    return db.query(models.Warranty).all()

@app.get("/warranties/user/{owner}", response_model=List[schemas.Warranty])
def get_user_warranties(owner: str, db: Session = Depends(get_db)):
    return db.query(models.Warranty).filter(models.Warranty.owner == owner).all()

@app.get("/warranties/{serial_number}", response_model=schemas.Warranty)
def lookup_warranty(serial_number: str, db: Session = Depends(get_db)):
    warranty = db.query(models.Warranty).filter(models.Warranty.serial_number == serial_number).first()
    if warranty is None:
        raise HTTPException(status_code=404, detail="Warranty not found")
    return warranty

@app.put("/warranties/{warranty_id}", response_model=schemas.Warranty)
def update_warranty(warranty_id: int, warranty_update: schemas.WarrantyCreate, db: Session = Depends(get_db)):
    warranty = db.query(models.Warranty).filter(models.Warranty.id == warranty_id).first()
    if not warranty:
        raise HTTPException(status_code=404, detail="Warranty not found")
    
    for key, value in warranty_update.model_dump().items():
        setattr(warranty, key, value)
        
    db.commit()
    db.refresh(warranty)
    return warranty

@app.delete("/warranties/{warranty_id}")
def delete_warranty(warranty_id: int, db: Session = Depends(get_db)):
    warranty = db.query(models.Warranty).filter(models.Warranty.id == warranty_id).first()
    if not warranty:
        raise HTTPException(status_code=404, detail="Warranty not found")
    db.delete(warranty)
    db.commit()
    return {"message": "Warranty deleted successfully"}

# --- Analytics Endpoints ---
@app.get("/analytics/warranty-registrations")
def get_warranty_registrations(db: Session = Depends(get_db)):
    # Fetch all warranties with purchase dates
    warranties = db.query(models.Warranty.purchase_date, models.Product.name)\
        .join(models.Product, models.Warranty.product_id == models.Product.id).all()
    
    data = [{"purchase_date": w[0].strftime("%Y-%m-%d"), "product_name": w[1]} for w in warranties]
    return data
