"""Helper utility functions following enterprise patterns.

Provides reusable utility functions for data validation, formatting,
and common operations with comprehensive error handling.
"""

from typing import Union, List, Any
import re
import logging

logger = logging.getLogger(__name__)


def format_number(value: Union[int, float], precision: int = 2) -> str:
    """Format a number for display with specified precision.

    Args:
        value: Number to format
        precision: Number of decimal places (default: 2)

    Returns:
        Formatted number string

    Examples:
        >>> format_number(1234.5678)
        '1,234.57'
        >>> format_number(1000000, precision=0)
        '1,000,000'
    """
    if not isinstance(value, (int, float)):
        return str(value)

    if isinstance(value, int) or value.is_integer():
        return f"{int(value):,}"

    return f"{value:,.{precision}f}"


def validate_input_range(
    value: Union[int, float],
    min_value: Union[int, float],
    max_value: Union[int, float],
    field_name: str = "Value"
) -> None:
    """Validate that a value is within specified range.

    Args:
        value: Value to validate
        min_value: Minimum allowed value (inclusive)
        max_value: Maximum allowed value (inclusive)
        field_name: Name of field for error messages

    Raises:
        ValueError: If value is out of range

    Examples:
        >>> validate_input_range(5, 1, 10)
        >>> validate_input_range(15, 1, 10)
        Traceback (most recent call last):
        ...
        ValueError: Value must be between 1 and 10, got 15
    """
    if not isinstance(value, (int, float)):
        raise ValueError(f"{field_name} must be numeric, got {type(value).__name__}")

    if value < min_value or value > max_value:
        raise ValueError(
            f"{field_name} must be between {min_value} and {max_value}, got {value}"
        )

    logger.debug(f"Validated {field_name}: {value} is within [{min_value}, {max_value}]")


def sanitize_string(text: str, max_length: int = 1000) -> str:
    """Sanitize string input by removing potentially harmful characters.

    Args:
        text: String to sanitize
        max_length: Maximum allowed length (default: 1000)

    Returns:
        Sanitized string

    Raises:
        ValueError: If input is not a string or exceeds max length

    Examples:
        >>> sanitize_string("Hello World!")
        'Hello World!'
        >>> sanitize_string("Test<script>alert('xss')</script>")
        'Testscriptalert('xss')/script'
    """
    if not isinstance(text, str):
        raise ValueError(f"Input must be a string, got {type(text).__name__}")

    if len(text) > max_length:
        raise ValueError(f"String exceeds maximum length of {max_length} characters")

    # Remove potentially harmful characters
    sanitized = re.sub(r"[<>{}\[\]]", "", text)

    # Remove multiple consecutive spaces
    sanitized = re.sub(r"\s+", " ", sanitized)

    # Trim whitespace
    sanitized = sanitized.strip()

    logger.debug(f"Sanitized string: '{text}' -> '{sanitized}'")
    return sanitized


def parse_numeric_list(text: str, delimiter: str = ",") -> List[float]:
    """Parse a delimited string into a list of numeric values.

    Args:
        text: String containing delimited numbers
        delimiter: Delimiter character (default: comma)

    Returns:
        List of parsed numeric values

    Raises:
        ValueError: If parsing fails or non-numeric values are found

    Examples:
        >>> parse_numeric_list("1, 2, 3, 4, 5")
        [1.0, 2.0, 3.0, 4.0, 5.0]
        >>> parse_numeric_list("1.5|2.5|3.5", delimiter="|")
        [1.5, 2.5, 3.5]
    """
    if not isinstance(text, str):
        raise ValueError(f"Input must be a string, got {type(text).__name__}")

    if not text.strip():
        raise ValueError("Input string is empty")

    try:
        # Split by delimiter and convert to float
        values = [float(x.strip()) for x in text.split(delimiter) if x.strip()]

        if not values:
            raise ValueError("No valid numeric values found")

        logger.debug(f"Parsed {len(values)} numeric values from string")
        return values

    except ValueError as e:
        raise ValueError(f"Failed to parse numeric list: {str(e)}")


def truncate_text(text: str, max_length: int = 100, suffix: str = "...") -> str:
    """Truncate text to specified length with suffix.

    Args:
        text: Text to truncate
        max_length: Maximum length (default: 100)
        suffix: Suffix to append if truncated (default: "...")

    Returns:
        Truncated text

    Examples:
        >>> truncate_text("Short text", max_length=20)
        'Short text'
        >>> truncate_text("This is a very long text that needs truncation", max_length=20)
        'This is a very lo...'
    """
    if not isinstance(text, str):
        return str(text)

    if len(text) <= max_length:
        return text

    truncated = text[:max_length - len(suffix)] + suffix
    logger.debug(f"Truncated text from {len(text)} to {len(truncated)} characters")
    return truncated


def safe_divide(numerator: Union[int, float], denominator: Union[int, float], default: float = 0.0) -> float:
    """Safely divide two numbers with default value for division by zero.

    Args:
        numerator: Number to divide
        denominator: Number to divide by
        default: Default value if denominator is zero (default: 0.0)

    Returns:
        Result of division or default value

    Examples:
        >>> safe_divide(10, 2)
        5.0
        >>> safe_divide(10, 0)
        0.0
        >>> safe_divide(10, 0, default=-1.0)
        -1.0
    """
    if not isinstance(numerator, (int, float)) or not isinstance(denominator, (int, float)):
        logger.warning(f"Non-numeric inputs to safe_divide: {type(numerator)}, {type(denominator)}")
        return default

    if denominator == 0:
        logger.warning(f"Division by zero attempted: {numerator} / 0, returning default {default}")
        return default

    return numerator / denominator