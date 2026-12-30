# Pydantic Practice

My hands-on notes and exercises learning **Pydantic v2** with Python 3.14 and `uv`.

## Topics Covered

| Module | Files | What I Practiced |
|--------|-------|------------------|
| **01_foundation** | [first_model.py](01_foundation/examples/first_model.py), [prod_model_starter.py](01_foundation/assignments/prod_model_starter.py) | `BaseModel`, type annotations, default values, type coercion, dict unpacking (`**`) |
| **02_fields_validation** | [fields.py](02_fields_validation/fields.py), [employee_model.py](02_fields_validation/employee_model.py) | `Field()` constraints (`min_length`, `max_length`, `ge`), metadata, `Optional`, `List` |
| **03_model_behavior** | [validator.py](03_model_behavior/validator.py), [booking_model.py](03_model_behavior/booking_model.py) | `@field_validator`, `@model_validator`, `@computed_field`, `model_dump_json()` |
| **04_nested_models** | [example.py](04_nested_models/example.py), [course_model.py](04_nested_models/course_model.py) | Nested models, self-referencing models, forward references, `model_rebuild()` |

## How to Run

```bash
uv run <path-to-file>.py
```

Example:

```bash
uv run 04_nested_models/example.py
```
