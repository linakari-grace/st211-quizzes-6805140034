
# Quiz 04 - Pytest Features and Markers

## About the Folder
This folder contains exercises about different pytest features, including collections, floating-point comparisons, markers, skipped tests, and expected failures.

## Files
- `shopping.py` – Contains the shopping program.
- `test_collections.py` – Tests using collections.
- `test_floats.py` – Tests floating-point values.
- `test_markers.py` – Demonstrates pytest markers.
- `test_shopping.py` – Tests the shopping program.
- `test_skips.py` – Demonstrates skipped tests.
- `test_xfail.py` – Demonstrates expected failures.
- `pytest.ini` – Contains pytest configuration.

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

Run shopping tests only:

```bash
pytest test_shopping.py -v
```

## Expected Results
The tests should demonstrate different pytest features. Skipped tests should show as `SKIPPED`, and expected failures should show as `XFAIL` when their conditions are met.

## Sample Output

```text
================ test session starts ================
collected 8 items

test_collections.py .                           [ 12%]
test_floats.py .                                [ 25%]
test_markers.py ...                             [ 62%]
test_shopping.py .                              [ 75%]
test_skips.py s                                 [ 87%]
test_xfail.py x                                 [100%]

================ 6 passed, 1 skipped, 1 xfailed ================
```
