from pydantic import BaseModel, field_validator, model_validator, computed_field
from typing import Optional

class User(BaseModel):
    username: str
    
    @field_validator('username') # Validates one specific field (e.g. just username)
    def length_check(cls, v):
        if len(v) < 3:
            raise ValueError("Username must be at least 3 characters long")
        return v

signup_data = {
    "username": "mintu"
}

user = User(**signup_data)
print(user.username)

class SignupData(BaseModel):
    passward: str
    confirm_password: str
    
    # raw input  →  [mode='before']  →  Pydantic validates/converts types  →  [mode='after']  →  final value/model
    @model_validator(mode='after') # Validates the whole model (can see multiple fields at once)
    def pass_checker(self):
        if self.passward == self.confirm_password:
            return self
        raise ValueError("Passwords do not match")

signup_data = {
    "passward": "Password@123!",
    "confirm_password": "Password@123!"
}

signup = SignupData(**signup_data)
print(signup.passward)
print(signup.confirm_password)

class Product(BaseModel):
    price: float
    quantity: int

    @computed_field
    @property
    def total_price(self) -> float:
        return self.price * self.quantity

demo_data = {
    "price": 10,
    "quantity": 2
}

product = Product(**demo_data)
print(product.total_price)

print(product.model_dump_json())
# print(Product.model_json_schema(mode='serialization')['properties']['total_price'])