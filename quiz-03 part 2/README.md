
# Quiz 03 Part 2 - Positive and Negative Testing

## About the Folder
This folder contains exercises about positive and negative testing. Positive tests check valid inputs, while negative tests check invalid inputs.

## Files
- `validators.py` – Contains the validation functions.
- `test_positive.py` – Tests valid inputs.
- `test_negative.py` – Tests invalid inputs.

## Requirements
- Python 3
- pytest

Install pytest if needed:

```bash
pip install pytest
```

## How to Run

Run all tests:

```bash
pytest -v
```

Run positive tests:

```bash
pytest test_positive.py -v
```

Run negative tests:

```bash
pytest test_negative.py -v
```

## Expected Results
Positive tests should pass for valid inputs. Negative tests should check that invalid inputs are handled correctly.

## Sample Output

```text
================ test session starts ================
collected 6 items

test_positive.py ...                            [ 50%]
test_negative.py ...                            [100%]

================= 6 passed in 0.02s ==================
```
