from fastapi import APIRouter, HTTPException
from models import Product

router = APIRouter()

# Dummy data - baad me database se replace karenge
fake_products_db = [
    {"product_id": 1, "name": "Wireless Mouse", "price": 599.0, "stock": 25},
    {"product_id": 2, "name": "Bluetooth Headphones", "price": 1499.0, "stock": 0},
    {"product_id": 3, "name": "Laptop Stand", "price": 899.0, "stock": 12},
]

@router.get("/products/{product_id}", response_model=Product)
def get_product(product_id: int):
    for product in fake_products_db:
        if product["product_id"] == product_id:
            return product
    raise HTTPException(status_code=404, detail="Product not found")

@router.get("/products", response_model=list[Product])
def get_all_products():
    return fake_products_db

