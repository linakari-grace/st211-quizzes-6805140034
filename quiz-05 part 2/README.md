
# Quiz 05 Part 2 - Data-Driven Testing

## About the Folder
This folder contains exercises about data-driven testing. It demonstrates how test cases can use data from CSV and JSON files instead of writing every test case separately.

## Files
- `validate.py` - Contains the login validation function.
- `logins.csv` - Contains login test data in CSV format.
- `test_cases.json` - Contains test data in JSON format.
- `test_csv_driven.py` - Runs tests using data from a CSV file.
- `test_data_driven.py` - Runs tests using data from a JSON file.
- `test_browsers.py` - Contains browser-related test cases.
- `test_param_fixture.py` - Demonstrates parametrized tests with fixtures.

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

Run CSV-driven tests:

```bash
pytest test_csv_driven.py -v
```

Run JSON-driven tests:

```bash
pytest test_data_driven.py -v
```

## Expected Results
- The program should validate login inputs correctly.
- CSV and JSON test data should be loaded and used in the tests.
- Each test case should produce the expected result.

## Sample Output
```text
================ test session starts ================
collected 6 items

test_browsers.py ..
test_csv_driven.py ..
test_data_driven.py .
test_param_fixture.py .

================= 6 passed ==========================
```
