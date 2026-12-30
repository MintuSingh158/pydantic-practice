from pydantic import BaseModel

class User(BaseModel):
    id: int
    name: str
    is_active: bool

# Pydantic automatically converts these to the correct types
input_data = {
    "id": '1',
    "name": "Mintu",
    "is_active": 'True'
}

user = User(**input_data)
print(user)