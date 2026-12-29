
# Quiz 02 - Calculator and Basic Testing

## About the Folder
This folder contains a simple calculator program and tests for basic calculations and error handling. It demonstrates how to use pytest to check Python functions.

## Files
- `calculator.py` - Contains the calculator functions.
- `test_calculator.py` - Tests the calculator functions.
- `test_exceptions.py` - Tests how the program handles errors and exceptions.
- `test_first.py` - Contains basic pytest tests.
- `requirements.txt` - Lists the required Python packages.

## Requirements
- Python 3
- pytest

Install the required packages:

```bash
pip install -r requirements.txt
```

## How to Run
Run all tests:

```bash
pytest -v
```

Run only calculator tests:

```bash
pytest test_calculator.py -v
```

Run exception tests:

```bash
pytest test_exceptions.py -v
```

## Expected Results
- Calculator functions should return the correct results.
- Exception tests should check that errors are handled correctly.
- Basic tests should run successfully.

## Sample Output
```text
================ test session starts ================
collected 8 items

test_calculator.py .....
test_exceptions.py ..
test_first.py .

================= 8 passed ==========================
```
