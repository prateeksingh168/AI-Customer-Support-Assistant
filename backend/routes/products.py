from fastapi import APIRouter, HTTPException
from models import Product

router = APIRouter(prefix="/products", tags=["Products"])

fake_products_db = [
    {"product_id": 1, "name": "Wireless Mouse", "price": 599.0, "stock": 25},
    {"product_id": 2, "name": "Bluetooth Headphones", "price": 1499.0, "stock": 0},
    {"product_id": 3, "name": "Laptop Stand", "price": 899.0, "stock": 12},
]

@router.get("/", response_model=list[Product], summary="Get all products")
def get_all_products():
    return fake_products_db

@router.get("/{product_id}", response_model=Product, summary="Get single product")
def get_product(product_id: int):
    for product in fake_products_db:
        if product["product_id"] == product_id:
            return product
    raise HTTPException(status_code=404, detail="Product not found")