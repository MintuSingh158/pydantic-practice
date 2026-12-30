# Pydantic Practice

A hands-on learning repository documenting my progress mastering **Pydantic v2** with Python 3.14 and `uv`. Each module pairs focused examples with practical model-building exercises, progressing from basic validation to nested/self-referencing models and upcoming FastAPI & settings integration.

---

## Learning Progress

| # | Module | Status | Key Concepts Covered |
|---|--------|--------|----------------------|
| 01 | **Foundation** | Completed | `BaseModel`, type annotations, type coercion, default values, dictionary unpacking (`**`) |
| 02 | **Fields & Validation** | Completed | `Field(...)` constraints (`min_length`, `max_length`, `ge`), metadata (`description`, `examples`), `Optional`, `List` |
| 03 | **Model Behavior** | Completed | `@field_validator`, `@model_validator` (`mode='before'` vs `mode='after'`), `@computed_field`, `model_dump()` & `model_dump_json()` |
| 04 | **Nested Models** | Completed | Model composition, self-referencing models, forward references, `model_rebuild()`, recursive JSON serialization |
| 05 | **Settings Management** | Up Next | `pydantic-settings`, `.env` loading with `python-dotenv`, dependency injection (`get_settings`) |
| 06 | **FastAPI Integration** | Up Next | Request/response schemas, automatic OpenAPI docs, `Depends(get_settings)` |

**Progress:** `4 / 6` modules completed (`67%`)

---

## Module Breakdown

### `01_foundation`
- [`examples/first_model.py`](01_foundation/examples/first_model.py) — Built a `User` model (`id`, `name`, `is_active`) and instantiated it using dictionary unpacking (`User(**input_data)`).
- [`assignments/prod_model_starter.py`](01_foundation/assignments/prod_model_starter.py) — Implemented a `Product` model with a default value (`in_stock: bool = False`) and observed automatic type coercion (`"120000"` → `120000.0`).

### `02_fields_validation`
- [`fields.py`](02_fields_validation/fields.py) — Explored typed collection and optional fields with `Cart` and `BlogPost` (`image_url: Optional[str] = None`).
- [`employee_model.py`](02_fields_validation/employee_model.py) — Built an `Employee` model using `Field` constraints and metadata (`min_length`, `max_length`, `ge=10000`, `description`, `examples`).

### `03_model_behavior`
- [`validator.py`](03_model_behavior/validator.py) — Practiced all three core behavior tools:
  - `User` — single-field validation with `@field_validator('username')`.
  - `SignupData` — cross-field validation with `@model_validator(mode='after')` using `self`.
  - `Product` — derived read-only attributes with `@computed_field` + `@property`, return type annotations, and `model_dump_json()`.
- [`booking_model.py`](03_model_behavior/booking_model.py) — Completed a `Booking` model combining `Field(ge=1)` validation on `nights`, a computed `total_amount` property (`nights * rate_per_night`), and JSON serialization.

### `04_nested_models`
- [`example.py`](04_nested_models/example.py) — Built nested `User` → `Address` models and a recursive self-referencing `Comment` model (`replies: Optional[List["Comment"]] = None`) finalized with `Comment.model_rebuild()`.
- [`course_model.py`](04_nested_models/course_model.py) — Designed a multi-level hierarchy: `Course` → `List[Module]` → `List[Lesson]`.

---

## Project Structure

```text
pydantic practice/
├── 01_foundation/
│   ├── assignments/
│   │   └── prod_model_starter.py
│   └── examples/
│       └── first_model.py
├── 02_fields_validation/
│   ├── employee_model.py
│   └── fields.py
├── 03_model_behavior/
│   ├── booking_model.py
│   └── validator.py
├── 04_nested_models/
│   ├── course_model.py
│   └── example.py
├── main.py
├── pyproject.toml
├── uv.lock
└── README.md
```

---

## Tech Stack

- **Python:** `>=3.14`
- **Package Manager:** `uv`
- **Installed Packages** (from [`pyproject.toml`](pyproject.toml)):
  - `pydantic>=2.14.4`
  - `pydantic-settings>=2.16.4`
  - `python-dotenv>=1.2.5`
  - `fastapi>=0.169.1`
  - `uvicorn>=0.58.0`

---

## Running Examples

Install dependencies (if needed) and run any practice script with `uv`:

```bash
uv sync
uv run 01_foundation/examples/first_model.py
uv run 03_model_behavior/validator.py
uv run 03_model_behavior/booking_model.py
uv run 04_nested_models/example.py
uv run 04_nested_models/course_model.py
```

---

## Key Takeaways So Far

- **`**data` unpacking** expands a Python `dict` into keyword arguments expected by `BaseModel`.
- **`@field_validator` vs `@model_validator`:** validate a single field vs. multiple fields together (`mode='before'` handles raw input; `mode='after'` runs on validated, typed data).
- **`@computed_field` requires a return type annotation** so Pydantic can build serialization schemas and include derived properties in `model_dump()` / `model_dump_json()`.
- **`model_dump()` vs `model_dump_json()`:** returns a Python `dict` vs. a JSON `str`.
- **Forward referencing:** self-referencing models use quoted type hints (e.g. `List["Comment"]`) paired with `Model.model_rebuild()`.
