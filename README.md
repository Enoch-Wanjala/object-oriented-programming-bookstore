# Bookstore OOP Lab

This project models a small bookstore using two Python classes: `Book` and `Coffee`.
It was completed with a test-driven workflow using the tests in `lib/testing`.

## Features

- Create a `Book` with a title and page count.
- Validate that `Book.page_count` is an integer.
- Turn a book page with `Book.turn_page()`.
- Create a `Coffee` with a size and price.
- Validate that `Coffee.size` is `Small`, `Medium`, or `Large`.
- Add a tip with `Coffee.tip()`, which prints a message and increases the price by 1.

## Completed Tests

![Completed pytest results](docs/test-results.svg)

## Project Structure

```text
lib/
  book.py
  coffee.py
  testing/
    book_test.py
    coffee_test.py
```

## Setup

Install dependencies with Pipenv:

```console
pipenv install
```

Run the full test suite:

```console
pipenv run pytest -q
```

Run one test file at a time:

```console
pipenv run pytest -x lib/testing/book_test.py
pipenv run pytest -x lib/testing/coffee_test.py
```

## Technologies

- Python
- Pipenv
- Pytest
