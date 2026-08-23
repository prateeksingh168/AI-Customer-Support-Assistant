from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import orders, complaints, products, escalate

app = FastAPI(title="AI Customer Support Assistant - Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # abhi ke liye sabko allow, production me specific URLs denge
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(orders.router)
app.include_router(complaints.router)
app.include_router(products.router)
app.include_router(escalate.router)

@app.get("/")
def read_root():
    return {"message": "Backend is running successfully!"}