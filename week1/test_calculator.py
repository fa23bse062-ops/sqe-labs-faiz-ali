import pytest
from calculator import add, subtract, divide

# ─── Arithmetic Tests ───────────────────────────────────────
@pytest.mark.arithmetic
def test_add_two_positive_integers():
    """Testing basic addition."""
    assert add(2, 3) == 5

@pytest.mark.arithmetic
def test_subtract_positive_result():
    assert subtract(10, 4) == 6

# ─── Edge Case Tests ────────────────────────────────────────
@pytest.mark.arithmetic
@pytest.mark.edge_case
def test_divide_by_zero_raises_value_error():
    """Testing division by zero edge case."""
    with pytest.raises(ValueError):
        divide(10, 0)