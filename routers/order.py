from fastapi import APIRouter

order = APIRouter()


@order.get("/")
def get_all_orders():
    return {
        "orders": [
            {"id": 1, "item": "Laptop", "quantity": 1},
            {"id": 2, "item": "Mouse", "quantity": 2},
            {"id": 3, "item": "Keyboard", "quantity": 1},
        ]
    }
