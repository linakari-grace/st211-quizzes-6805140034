
# Quiz 06 Part 2 - Mock Side Effects

## About the Folder
This folder contains exercises about mock objects and side effects in Python testing. It demonstrates how to control mock behavior and test different situations.

## Files
- `weather.py` - Contains the weather-related functions.
- `test_mock_basics.py` - Demonstrates basic mocking.
- `test_return_value.py` - Tests mock return values.
- `test_side_effect_exception.py` - Demonstrates using a mock to raise an exception.
- `test_side_effect_list.py` - Demonstrates using a list of side effects.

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

Run basic mock tests:

```bash
pytest test_mock_basics.py -v
```

Run side-effect tests:

```bash
pytest test_side_effect_exception.py test_side_effect_list.py -v
```

## Expected Results
- Basic mock tests should run successfully.
- Mock return values should match the expected values.
- Exception tests should check how errors are handled.
- List side effects should return different results during repeated calls.

## Sample Output
```text
================ test session starts ================
collected 4 items

test_mock_basics.py .
test_return_value.py .
test_side_effect_exception.py .
test_side_effect_list.py .

================= 4 passed ==========================
```
