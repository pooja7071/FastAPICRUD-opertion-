from fastapi import FastAPI, Depends, Query
from sqlalchemy.orm import Session
from app.database import Base, engine, get_db
from app import models, schemas, crud

Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI Machine Test")

@app.get("/")
def root():
    return {"message": "FastAPI Machine Test API"}

# Category APIs
@app.get("/api/categories", response_model=schemas.PaginatedCategories)
def list_categories(page: int = Query(1, ge=1), size: int = Query(10, ge=1, le=100), db: Session = Depends(get_db)):
    skip = (page - 1) * size
    total, items = crud.get_categories(db, skip=skip, limit=size)
    return {"total": total, "page": page, "size": size, "items": items}

@app.post("/api/categories", response_model=schemas.CategoryOut, status_code=201)
def create_category(category: schemas.CategoryCreate, db: Session = Depends(get_db)):
    return crud.create_category(db, category)

@app.get("/api/categories/{id}", response_model=schemas.CategoryOut)
def get_category(id: int, db: Session = Depends(get_db)):
    return crud.get_category(db, id)

@app.put("/api/categories/{id}", response_model=schemas.CategoryOut)
def update_category(id: int, category: schemas.CategoryUpdate, db: Session = Depends(get_db)):
    return crud.update_category(db, id, category)

@app.delete("/api/categories/{id}")
def delete_category(id: int, db: Session = Depends(get_db)):
    return crud.delete_category(db, id)

# Product APIs
@app.get("/api/products", response_model=schemas.PaginatedProducts)
def list_products(page: int = Query(1, ge=1), size: int = Query(10, ge=1, le=100), db: Session = Depends(get_db)):
    skip = (page - 1) * size
    total, items = crud.get_products(db, skip=skip, limit=size)
    return {"total": total, "page": page, "size": size, "items": items}

@app.post("/api/products", response_model=schemas.ProductOut, status_code=201)
def create_product(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    return crud.create_product(db, product)

@app.get("/api/products/{id}", response_model=schemas.ProductDetailOut)
def get_product(id: int, db: Session = Depends(get_db)):
    return crud.get_product(db, id)

@app.put("/api/products/{id}", response_model=schemas.ProductOut)
def update_product(id: int, product: schemas.ProductUpdate, db: Session = Depends(get_db)):
    return crud.update_product(db, id, product)

@app.delete("/api/products/{id}")
def delete_product(id: int, db: Session = Depends(get_db)):
    return crud.delete_product(db, id)