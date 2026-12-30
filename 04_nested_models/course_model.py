from pydantic import BaseModel #type: ignore
from typing import List

# TODO: Create Course model
# Each Course has modules
# Each Module has lessons

class Lesson(BaseModel):
    id: int
    title: str

class Module(BaseModel):
    id: int
    name: str
    lessons: List["Lesson"]

class Course(BaseModel):
    id: int
    title: str
    modules: List["Module"]

data = {
    "id": 1,
    "title": "Python",
    "modules": [
        {
            "id": 1,
            "name": "Introduction",
            "lessons": [
                {"id": 1, "title": "Basics"},
                {"id": 2, "title": "Variables"}
            ]
        },
        {
            "id": 2,
            "name": "Functions",
            "lessons": [
                {"id": 3, "title": "Function Definition"},
                {"id": 4, "title": "Function Arguments"}
            ]
        }
    ]
}

print(Course(**data))