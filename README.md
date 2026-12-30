# Fire — Python Utilities & FastAPI Service

A lightweight, type-hinted Python project combining core string/numerical utility functions with a FastAPI REST API backed by Pydantic validation, logging, error handling, and a `pytest` test suite.

## Project Structure

```text
Day1/
├── app/
│   ├── __init__.py       # Exposes package utilities
│   ├── main.py           # FastAPI application, logging, and /div endpoint
│   └── utils.py          # Core utility functions
├── tests/
│   ├── test_api.py       # API tests (3 test cases)
│   └── test_utils.py     # Unit tests (6 test cases)
├── .gitignore
├── README.md
└── requirements.txt

```

## Features

### 1. FastAPI Endpoint (`app/main.py`)

* **`POST /div`**: Divides `num1` by `num2` with Pydantic validation, request logging, and `HTTPException` error handling:
* **Request (`PredictRequest`)**:
* `num1` (`float`): Numerator (returns `400` if `0`).
* `num2` (`int`): Denominator, constrained to `0 < num2 <= 20` (`Field(gt=0, le=20)`).


* **Response (`PredictResponse`)**:
* `ans` (`float`): Quotient (`num1 / num2`).





### 2. Utility Functions (`app/utils.py`)

* **`clean_text(text: str) -> str`**: Removes all spaces from a string and converts all characters to lowercase.
* **`avg_score(num: list[int]) -> float`**: Calculates the arithmetic mean of a list of integers.
* **`is_pass(score: int) -> bool`**: Returns `True` if the integer score is `40` or higher, and `False` otherwise.

## Day 3 Updates

* Added structured `logging` (`INFO` for incoming `/div` requests, `WARNING` when `num1` is zero) and `HTTPException(status_code=400)` error handling in `app/main.py`.
* Added `tests/test_api.py` covering `200`, `422`, and `400` responses via FastAPI `TestClient`.

## Day 4 — Docker
- Added `Dockerfile` (`python:3.12-slim`, Uvicorn on `0.0.0.0:8000`) and `.dockerignore`.
- Build: `docker build -t fire-api .`
- Run: `docker run -p 8000:8000 fire-api`

## Prerequisites

* **Python 3.10+**
* **Dependencies**: `fastapi`, `uvicorn`, `pydantic`, `pytest`, `httpx2` (listed in `requirements.txt`)

## Setup & Installation

1. **Clone the repository:**
```bash
git clone [https://github.com/darshanpkumar/Fire.git](https://github.com/darshanpkumar/Fire.git)
cd Fire

```


2. **Create and activate a virtual environment (Windows):**
```powershell
python -m venv .venv
.venv\Scripts\activate

```


3. **Install dependencies:**
```bash
pip install -r requirements.txt

```



## Usage

### Running the FastAPI Server

Start the Uvicorn development server from the project root directory:

```bash
uvicorn app.main:app --reload

```

* **Interactive Swagger UI**: Open `http://127.0.0.1:8000/docs` in your browser to test `POST /div`.
* **Example Request (`POST /div`)**:
```json
{
  "num1": 10.0,
  "num2": 2
}

```


* **Example Response**:
```json
{
  "ans": 5.0
}

```



## Running Tests

Execute the `pytest` suite from the project root directory:

```bash
python -m pytest -v

```