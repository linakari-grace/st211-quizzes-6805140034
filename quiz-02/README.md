
# Quiz 02 - Fixtures and Test Dependencies

## About the Folder
This folder contains exercises about using pytest fixtures and understanding the relationship between tests. It includes examples for bank and grades programs.

## Files

### bank
- `bank.py` – Bank program.
- `test_bank.py` – Tests for the bank program.
- `test_dependent.py` – Demonstrates dependent tests.
- `test_independent.py` – Demonstrates independent tests.
- `test_named.py` – Contains named tests.
- `test_bad_example.py` – Shows an example of a problematic test.
- `README.md` – Information about the bank exercise.

### grades
- `grades.py` – Grades program.
- `test_grades.py` – Tests for the grades program.
- `README.md` – Information about the grades exercise.

## Requirements
- Python 3
- pytest

Install pytest if needed:

```bash
pip install pytest
```

## How to Run

Run the bank tests:

```bash
cd bank
pytest -v
```

Run the grades tests:

```bash
cd ../grades
pytest -v
```

## Expected Results
The tests should check whether the bank and grades programs work correctly. The exercises also show how fixtures can be reused and how tests can depend on or work independently of each other.

## Sample Output

Example bank test output:

```text
================ test session starts ================
collected 4 items

test_bank.py ....                              [100%]

================= 4 passed in 0.03s ==================
```
