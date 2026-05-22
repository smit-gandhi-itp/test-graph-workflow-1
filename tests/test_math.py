"""Unit tests for math module.

Comprehensive test suite covering all mathematical operations,
error handling, and edge cases.
"""

import pytest
from math import add, subtract, multiply, divide, power, calculate_statistics, percentage
from math import MathError, InvalidInputError, DivisionByZeroError


class TestBasicOperations:
    """Test basic arithmetic operations."""

    def test_add_integers(self):
        """Test addition of integers."""
        assert add(5, 3) == 8
        assert add(-5, 3) == -2
        assert add(0, 0) == 0

    def test_add_floats(self):
        """Test addition of floating point numbers."""
        assert add(2.5, 1.5) == 4.0
        assert add(0.1, 0.2) == pytest.approx(0.3)

    def test_subtract_integers(self):
        """Test subtraction of integers."""
        assert subtract(10, 3) == 7
        assert subtract(3, 10) == -7
        assert subtract(0, 0) == 0

    def test_subtract_floats(self):
        """Test subtraction of floating point numbers."""
        assert subtract(5.5, 2.5) == 3.0
        assert subtract(0.3, 0.1) == pytest.approx(0.2)

    def test_multiply_integers(self):
        """Test multiplication of integers."""
        assert multiply(4, 5) == 20
        assert multiply(-3, 4) == -12
        assert multiply(0, 100) == 0

    def test_multiply_floats(self):
        """Test multiplication of floating point numbers."""
        assert multiply(2.5, 4) == 10.0
        assert multiply(0.5, 0.5) == 0.25

    def test_divide_integers(self):
        """Test division of integers."""
        assert divide(10, 2) == 5.0
        assert divide(7, 2) == 3.5

    def test_divide_floats(self):
        """Test division of floating point numbers."""
        assert divide(10.0, 2.5) == 4.0
        assert divide(1.0, 3.0) == pytest.approx(0.333333, rel=1e-5)

    def test_divide_by_zero(self):
        """Test division by zero raises appropriate error."""
        with pytest.raises(DivisionByZeroError):
            divide(10, 0)

    def test_power_integers(self):
        """Test power operation with integers."""
        assert power(2, 3) == 8
        assert power(5, 2) == 25
        assert power(10, 0) == 1

    def test_power_floats(self):
        """Test power operation with floats."""
        assert power(2.0, 0.5) == pytest.approx(1.414213, rel=1e-5)
        assert power(4.0, 0.5) == 2.0


class TestInputValidation:
    """Test input validation and error handling."""

    def test_add_invalid_type(self):
        """Test addition with invalid input types."""
        with pytest.raises(InvalidInputError):
            add("5", 3)
        with pytest.raises(InvalidInputError):
            add(5, "3")

    def test_subtract_invalid_type(self):
        """Test subtraction with invalid input types."""
        with pytest.raises(InvalidInputError):
            subtract(None, 5)
        with pytest.raises(InvalidInputError):
            subtract(5, [])

    def test_multiply_invalid_type(self):
        """Test multiplication with invalid input types."""
        with pytest.raises(InvalidInputError):
            multiply({}, 5)
        with pytest.raises(InvalidInputError):
            multiply(5, {})

    def test_divide_invalid_type(self):
        """Test division with invalid input types."""
        with pytest.raises(InvalidInputError):
            divide(True, 5)
        with pytest.raises(InvalidInputError):
            divide(5, False)


class TestStatistics:
    """Test statistical calculation functions."""

    def test_calculate_statistics_basic(self):
        """Test basic statistical calculations."""
        numbers = [1, 2, 3, 4, 5]
        stats = calculate_statistics(numbers)

        assert stats["mean"] == 3.0
        assert stats["median"] == 3
        assert stats["min"] == 1
        assert stats["max"] == 5
        assert stats["count"] == 5
        assert stats["std_dev"] == pytest.approx(1.5811, rel=1e-3)

    def test_calculate_statistics_single_value(self):
        """Test statistics with single value."""
        numbers = [42]
        stats = calculate_statistics(numbers)

        assert stats["mean"] == 42.0
        assert stats["median"] == 42
        assert stats["std_dev"] == 0.0

    def test_calculate_statistics_empty_list(self):
        """Test statistics with empty list."""
        with pytest.raises(ValueError):
            calculate_statistics([])

    def test_calculate_statistics_invalid_input(self):
        """Test statistics with invalid input."""
        with pytest.raises(InvalidInputError):
            calculate_statistics("not a list")

        with pytest.raises(InvalidInputError):
            calculate_statistics([1, 2, "three", 4])


class TestPercentage:
    """Test percentage calculation."""

    def test_percentage_basic(self):
        """Test basic percentage calculations."""
        assert percentage(25, 100) == 25.0
        assert percentage(50, 200) == 25.0
        assert percentage(3, 12) == 25.0

    def test_percentage_zero_total(self):
        """Test percentage with zero total."""
        with pytest.raises(DivisionByZeroError):
            percentage(10, 0)

    def test_percentage_invalid_input(self):
        """Test percentage with invalid inputs."""
        with pytest.raises(InvalidInputError):
            percentage("10", 100)
        with pytest.raises(InvalidInputError):
            percentage(10, "100")