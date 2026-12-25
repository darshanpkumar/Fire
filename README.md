# Day1 — Python Utility Functions

A lightweight, type-hinted Python project containing helper utilities for string normalization, numerical averaging, and score evaluation, backed by a `pytest` unit test suite.

## Project Structure

```text
Day1/
├── app/
│   ├── __init__.py       # Exposes package utilities
│   ├── main.py           # Entry point demonstrating utility usage
│   └── utils.py          # Core utility functions
├── tests/
│   └── test_utils.py     # Unit tests (6 test cases)
├── .gitignore
├── README.md
└── requirements.txt
```

## Features (`app/utils.py`)

* **`clean_text(text: str) -> str`**: Removes all spaces from a string and converts all characters to lowercase.
* **`avg_score(num: list[int]) -> float`**: Calculates the arithmetic mean of a list of integers.
* **`is_pass(score: int) -> bool`**: Returns `True` if the integer score is `40` or higher, and `False` otherwise.

## Prerequisites

* **Python 3.10+**
* **`pytest`** (listed in `requirements.txt`)

## Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com<your-username>/<repo-name>.git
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

Run the main application from the `Day1` root directory:

```bash
python -m app.main
```

### Example (`app/main.py`)

```python
from app.utils import clean_text, avg_score, is_pass

print(clean_text("My name is DARSHAN"))   # Output: mynameisdarshan
print(avg_score([10, 20, 30, 40, 50]))    # Output: 30.0
print(is_pass(40))                        # Output: True
print(is_pass(30))                        # Output: False
```

## Running Tests

Execute the test suite using `pytest` from the `Day1` root directory:

```bash
python -m pytest
```

## Notes

* Passing an empty list (`[]`) to `avg_score()` raises a `ZeroDivisionError`.
