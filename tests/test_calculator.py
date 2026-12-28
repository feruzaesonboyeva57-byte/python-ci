import pytest
from calculator import Calculator

calc = Calculator()

def test_calc():
    assert calc.add(2, 3) == 5
    assert calc.subtract(10, 4) == 6
    assert calc.multiply(3, 4) == 12
    assert calc.divide(10, 2) == 5.0
    with pytest.raises(ValueError):
        calc.divide(5, 0)
