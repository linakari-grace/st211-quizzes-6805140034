Files

access.py – Contains the access control function.

shipping.py – Contains shipping cost and free shipping eligibility functions.

test_access.py – Tests the access control function.

test_shipping.py – Tests basic and express shipping calculations.

test_shipping_complete.py – Tests shipping calculations, invalid weight, heavy item surcharge, and free shipping eligibility.

Run Tests

Run all tests:

pytest -v

Run a specific test file:

pytest test_access.py -v
pytest test_shipping.py -v
pytest test_shipping_complete.py -v