from pydantic import BaseModel

# TODO: Create Produce model with id, name, price, in_stock

class Product(BaseModel):
    id: int
    name: str
    price: float
    in_stock: bool = False # This is default value. If not provided, it will be False

demo_data = {
    "id": 102,
    "name": "iPhone",
    "price": "120000",
    "in_stock": True
}

product = Product(**demo_data)
print(product)