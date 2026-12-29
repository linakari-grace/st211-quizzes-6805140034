
# Quiz 06 - Mocking and Testing

## About the Folder
This folder contains exercises about mocking in Python tests. Mocking allows us to replace real functions or services with fake objects so we can test code without using actual external services.

## Files
- `date_utils.py` - Contains date-related functions.
- `notifications.py` - Contains notification functions.
- `payment.py` - Contains payment-related functions.
- `userService.py` - Contains user service functions.
- `weather.py` - Contains weather-related functions.
- `test_date_utils.py` - Tests date-related functions.
- `test_notifications.py` - Tests notification functions.
- `test_payment.py` - Tests payment functions.
- `test_return_value.py` - Demonstrates setting mock return values.
- `test_verify_calls.py` - Demonstrates checking whether mocked functions were called.
- `test_weather.py` - Tests weather-related functions using mocks.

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
pytest test_payment.py -v
```

## Expected Results
- Tests should check the program functions.
- Mock objects should replace selected real functions or services.
- Tests should check return values and function calls.
- External services should not need to be accessed during mocked tests.

## Sample Output
```text
================ test session starts ================
collected 6 items

test_date_utils.py .
test_notifications.py .
test_payment.py .
test_return_value.py .
test_verify_calls.py .
test_weather.py .

================= 6 passed ==========================
```
