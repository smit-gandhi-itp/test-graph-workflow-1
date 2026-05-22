"""Enterprise-level mathematical utility module.

Provides robust mathematical operations with comprehensive error handling,
type validation, and documentation following enterprise coding standards.
"""

from typing import Union, List, Dict, Any
import logging
from statistics import mean, median, stdev

# Configure module logger
logger = logging.getLogger(__name__)


class MathError(Exception):
    """Base exception for math module errors."""
    pass


class InvalidInputError(MathError):
    """Raised when input validation fails."""
    pass


class DivisionByZeroError(MathError):
    """Raised when attempting to divide by zero."""
    pass


def validate_numeric_input(value: Any, parameter_name: str) -> None:
    """Validate that input is a numeric type.

    Args:
        value: Value to validate
        parameter_name: Name of the parameter for error messages

    Raises:
        InvalidInputError: If value is not numeric
    """
    if not isinstance(value, (int, float)):
        raise InvalidInputError(
            f"{parameter_name} must be a numeric type (int or float), "
            f"got {type(value).__name__}"
        )


def add(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """Add two numbers with type validation.

    Args:
        a: First number
        b: Second number

    Returns:
        Sum of a and b

    Raises:
        InvalidInputError: If inputs are not numeric

    Examples:
        >>> add(5, 3)
        8
        >>> add(2.5, 1.5)
        4.0
    """
    validate_numeric_input(a, "a")
    validate_numeric_input(b, "b")

    result = a + b
    logger.debug(f"Addition: {a} + {b} = {result}")
    return result


def subtract(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """Subtract second number from first with type validation.

    Args:
        a: Number to subtract from
        b: Number to subtract

    Returns:
        Difference of a and b

    Raises:
        InvalidInputError: If inputs are not numeric

    Examples:
        >>> subtract(10, 3)
        7
        >>> subtract(5.5, 2.5)
        3.0
    """
    validate_numeric_input(a, "a")
    validate_numeric_input(b, "b")

    result = a - b
    logger.debug(f"Subtraction: {a} - {b} = {result}")
    return result


def multiply(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """Multiply two numbers with type validation.

    Args:
        a: First number
        b: Second number

    Returns:
        Product of a and b

    Raises:
        InvalidInputError: If inputs are not numeric

    Examples:
        >>> multiply(4, 5)
        20
        >>> multiply(2.5, 4)
        10.0
    """
    validate_numeric_input(a, "a")
    validate_numeric_input(b, "b")

    result = a * b
    logger.debug(f"Multiplication: {a} * {b} = {result}")
    return result


def divide(a: Union[int, float], b: Union[int, float]) -> float:
    """Divide first number by second with validation and error handling.

    Args:
        a: Dividend
        b: Divisor

    Returns:
        Quotient of a divided by b

    Raises:
        InvalidInputError: If inputs are not numeric
        DivisionByZeroError: If divisor is zero

    Examples:
        >>> divide(10, 2)
        5.0
        >>> divide(7, 2)
        3.5
    """
    validate_numeric_input(a, "a")
    validate_numeric_input(b, "b")

    if b == 0:
        raise DivisionByZeroError("Cannot divide by zero")

    result = a / b
    logger.debug(f"Division: {a} / {b} = {result}")
    return result


def power(base: Union[int, float], exponent: Union[int, float]) -> Union[int, float]:
    """Raise base to the power of exponent.

    Args:
        base: Base number
        exponent: Exponent value

    Returns:
        Result of base raised to exponent

    Raises:
        InvalidInputError: If inputs are not numeric

    Examples:
        >>> power(2, 3)
        8
        >>> power(5, 2)
        25
    """
    validate_numeric_input(base, "base")
    validate_numeric_input(exponent, "exponent")

    result = base ** exponent
    logger.debug(f"Power: {base} ** {exponent} = {result}")
    return result


def calculate_statistics(numbers: List[Union[int, float]]) -> Dict[str, float]:
    """Calculate statistical measures for a list of numbers.

    Args:
        numbers: List of numeric values

    Returns:
        Dictionary containing statistical measures:
            - mean: Arithmetic mean
            - median: Middle value
            - std_dev: Standard deviation
            - min: Minimum value
            - max: Maximum value
            - count: Number of values

    Raises:
        InvalidInputError: If input is not a list or contains non-numeric values
        ValueError: If list is empty or has fewer than 2 elements for std dev

    Examples:
        >>> calculate_statistics([1, 2, 3, 4, 5])
        {'mean': 3.0, 'median': 3, 'std_dev': 1.58..., 'min': 1, 'max': 5, 'count': 5}
    """
    if not isinstance(numbers, list):
        raise InvalidInputError(f"Input must be a list, got {type(numbers).__name__}")

    if not numbers:
        raise ValueError("Cannot calculate statistics for empty list")

    # Validate all elements are numeric
    for i, num in enumerate(numbers):
        validate_numeric_input(num, f"numbers[{i}]")

    statistics = {
        "mean": mean(numbers),
        "median": median(numbers),
        "min": min(numbers),
        "max": max(numbers),
        "count": len(numbers),
    }

    # Standard deviation requires at least 2 values
    if len(numbers) >= 2:
        statistics["std_dev"] = stdev(numbers)
    else:
        statistics["std_dev"] = 0.0
        logger.warning("Standard deviation requires at least 2 values, returning 0.0")

    logger.debug(f"Statistics calculated for {len(numbers)} numbers: {statistics}")
    return statistics


def percentage(value: Union[int, float], total: Union[int, float]) -> float:
    """Calculate percentage of value relative to total.

    Args:
        value: Part value
        total: Total value

    Returns:
        Percentage (0-100)

    Raises:
        InvalidInputError: If inputs are not numeric
        DivisionByZeroError: If total is zero

    Examples:
        >>> percentage(25, 100)
        25.0
        >>> percentage(3, 12)
        25.0
    """
    validate_numeric_input(value, "value")
    validate_numeric_input(total, "total")

    if total == 0:
        raise DivisionByZeroError("Cannot calculate percentage with zero total")

    result = (value / total) * 100
    logger.debug(f"Percentage: ({value} / {total}) * 100 = {result}%")
    return result