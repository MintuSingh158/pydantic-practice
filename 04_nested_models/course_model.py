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

lesson1 = Lesson(id=101, title="Python Basics")
lesson2 = Lesson(id=102, title="Python Functions")

module1 = Module(id=1, name="Introduction", lessons=[lesson1, lesson2])
module2 = Module(id=2, name="Functions", lessons=[lesson1, lesson2])

course = Course(id=1, title="Python", modules=[module1, module2])

print(lesson1.model_dump_json())
print(module1)
print(course)
