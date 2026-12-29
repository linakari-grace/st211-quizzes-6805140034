
# Quiz 05 - Parametrized Testing

## About the Folder
This folder contains exercises about pytest parametrization. Parametrization allows one test function to run with different input values and expected results.

## Files
- `discount.py` - Contains discount calculation functions.
- `mathutils.py` - Contains mathematical functions.
- `test_discount.py` - Tests discount calculations.
- `test_discount_errors.py` - Tests errors in discount calculations.
- `test_factorial.py` - Tests factorial calculations.
- `test_multi.py` - Contains multiple test cases.
- `test_param.py` - Demonstrates parametrized tests.
- `test_param_ids.py` - Demonstrates custom test IDs.
- `test_param_marks.py` - Demonstrates markers with parametrized tests.
- `test_custom_ids.py` - Demonstrates custom IDs.
- `test_default_ids.py` - Demonstrates default test IDs.

## Requirements
- Python 3
- pytest

Install pytest:

```bash
pip install pytest
```

## How to Run
Run all tests:

```bash
pytest -v
```

Run a specific test file:

```bash
pytest test_discount.py -v
```

Run parametrized tests:

```bash
pytest test_param.py -v
```

## Expected Results
- Discount calculations should return the expected values.
- Mathematical functions should give correct results.
- Parametrized tests should run with different input values.
- Test IDs should help identify individual test cases.

## Sample Output
```text
================ test session starts ================
collected 10 items

test_discount.py ...
test_discount_errors.py ..
test_factorial.py .
test_multi.py .
test_param.py ...
 
================= 10 passed =========================
```
