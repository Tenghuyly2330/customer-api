from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI(title="Customer API", version="1.0.0")


class Customer(BaseModel):
    id: int
    name: str
    email: str


CUSTOMERS: list[Customer] = [
    Customer(id=1, name="Alisha", email="alisha@example.com"),
    Customer(id=2, name="Shreyas", email="shreyas@example.com"),
    Customer(id=3, name="Kunal", email="kunal@example.com"),
]


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "version": "1.0.0"}


@app.get("/customers", response_model=list[Customer])
def list_customers() -> list[Customer]:
    return CUSTOMERS


@app.get("/customers/{customer_id}", response_model=Customer)
def get_customer(customer_id: int) -> Customer:
    for customer in CUSTOMERS:
        if customer.id == customer_id:
            return customer
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Customer not found")
