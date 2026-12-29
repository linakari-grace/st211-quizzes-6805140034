# Quiz 05 Part 2 – Bookstore Testing

## Description
This part focuses on testing the bookstore application using **pytest**. It includes smoke tests to check the main functions and slow tests to check how the application handles a large number of products.

## Test Cases

### 1. Smoke Tests
There are 5 smoke tests to check the main functions of the bookstore application:

- **Registration:** Checks whether a new user can register successfully.
- **Login:** Checks whether a registered user can log in.
- **Product Saving:** Checks whether products can be saved in the catalog.
- **Add to Cart:** Checks whether products can be added to the shopping cart.
- **Checkout:** Checks whether the checkout process works correctly.

### 2. Slow Tests
There are 2 slow tests to check the application's performance when handling a large number of products:

- Tests adding 30,000 products.
- Tests adding 25,000 products.

These tests are marked with `@pytest.mark.slow` because they take longer to run than normal tests.

## How to Run the Tests

Run the smoke tests:

```bash
python -m pytest tests/test_bookstore.py -m smoke -v