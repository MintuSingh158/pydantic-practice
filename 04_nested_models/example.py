from pydantic import BaseModel
from typing import List, Optional

class Address(BaseModel):
    street: str
    city: str
    postalCode: str

class User(BaseModel):
    userId: int
    userName: str 
    address: Address # -> this is nested model referencing another model

class Comment(BaseModel):
    id: int
    content: str
    replies: Optional[List["Comment"]] = None # -> self referencing model. This is called Forward Referencing

Comment.model_rebuild()

address = Address(street="123 Main St", city="New York", postalCode="10001")
user = User(userId=1, userName="John Doe", address=address)
comment = Comment(id=1, content="First comment", replies=[Comment(id=2, content="Reply1 comment"), Comment(id=3, content="Reply2 comment", replies=[Comment(id=4, content="Reply1 of Reply2 comment")])])

print(user.model_dump_json())
print("\n")
print(comment.model_dump_json())