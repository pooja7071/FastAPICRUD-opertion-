from sqlalchemy.orm import Session
from fastapi import HTTPException
from app import models, schemas

# Category CRUD

def create_category(db: Session, category: schemas.CategoryCreate):
    db_category = models.Category(**category.model_dump())
    db.add(db_category)
    db.commit()
    db.refresh(db_category)
    return db_category

def get_category(db: Session, category_id: int):
    category = db.query(models.Category).filter(models.Category.id == category_id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    return category

def get_categories(db: Session, skip: int = 0, limit: int = 10):
    total = db.query(models.Category).count()
    items = db.query(models.Category).offset(skip).limit(limit).all()
    return total, items

def update_category(db: Session, category_id: int, category_data: schemas.CategoryUpdate):
    category = get_category(db, category_id)
    for key, value in category_data.model_dump(exclude_unset=True).items():
        setattr(category, key, value)
    db.commit()
    db.refresh(category)
    return category

def delete_category(db: Session, category_id: int):
    category = get_category(db, category_id)
    db.delete(category)
    db.commit()
    return {"message": "Category deleted successfully"}

# Product CRUD

def create_product(db: Session, product: schemas.ProductCreate):
    db_category = db.query(models.Category).filter(models.Category.id == product.category_id).first()
    if not db_category:
        raise HTTPException(status_code=400, detail="Category does not exist")
    db_product = models.Product(**product.model_dump())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

def get_product(db: Session, product_id: int):
    product = db.query(models.Product).filter(models.Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

def get_products(db: Session, skip: int = 0, limit: int = 10):
    total = db.query(models.Product).count()
    items = db.query(models.Product).offset(skip).limit(limit).all()
    return total, items

def update_product(db: Session, product_id: int, product_data: schemas.ProductUpdate):
    product = get_product(db, product_id)
    data = product_data.model_dump(exclude_unset=True)

    if "category_id" in data:
        category = db.query(models.Category).filter(models.Category.id == data["category_id"]).first()
        if not category:
            raise HTTPException(status_code=400, detail="Category does not exist")

    for key, value in data.items():
        setattr(product, key, value)

    db.commit()
    db.refresh(product)
    return product

def delete_product(db: Session, product_id: int):
    product = get_product(db, product_id)
    db.delete(product)
    db.commit()
    return {"message": "Product deleted successfully"}