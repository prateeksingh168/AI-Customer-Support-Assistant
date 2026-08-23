from pydantic import BaseModel
from typing import Optional

# Order ka data structure
class Order(BaseModel):
    order_id: int
    customer_name: str
    product_name: str
    status: str

# Complaint create karte waqt customer se jo data aayega
class ComplaintCreate(BaseModel):
    customer_name: str
    order_id: Optional[int] = None
    issue_description: str

# Complaint create hone ke baad response
class Complaint(BaseModel):
    ticket_id: int
    customer_name: str
    order_id: Optional[int] = None
    issue_description: str
    status: str

# Product ka data structure
class Product(BaseModel):
    product_id: int
    name: str
    price: float
    stock: int

# Complaint/ticket status update karne ke liye
class StatusUpdate(BaseModel):
    status: str