import pytest
from app.calculations import add, subtract, multiply, divide

# name the test function with the prefix "test_"

@pytest.mark.parametrize("x, y, expected", [
    (2, 3, 5),
    (-1, 1, 0),
    (0, 0, 0),
])

def test_add(x, y, expected):
    assert add(x, y) == expected

def test_subtract():
    assert subtract(5, 3) == 2
    assert subtract(1, 1) == 0
    assert subtract(0, 0) == 0

def test_multiply():
    assert multiply(2, 3) == 6
    assert multiply(-1, 1) == -1
    assert multiply(0, 0) == 0

def test_divide():
    assert divide(6, 3) == 2
    assert divide(-4, 2) == -2
    assert divide(0, 1) == 0