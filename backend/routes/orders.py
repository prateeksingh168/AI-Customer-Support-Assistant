from fastapi import APIRouter, HTTPException
from models import Order

router = APIRouter()

# Dummy data - baad me isko database se replace karenge
fake_orders_db = [
    {"order_id": 1, "customer_name": "Rahul Sharma", "product_name": "Wireless Mouse", "status": "Shipped"},
    {"order_id": 2, "customer_name": "Priya Singh", "product_name": "Bluetooth Headphones", "status": "Processing"},
    {"order_id": 3, "customer_name": "Aman Verma", "product_name": "Laptop Stand", "status": "Delivered"},
]

@router.get("/orders/{order_id}", response_model=Order)
def get_order_status(order_id: int):
    for order in fake_orders_db:
        if order["order_id"] == order_id:
            return order
    raise HTTPException(status_code=404, detail="Order not found")