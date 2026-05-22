"""Hello World demonstration module with enterprise-level code quality.

Demonstrates proper function documentation, error handling, logging,
and code organization patterns following enterprise standards.
"""

import logging
from typing import Optional, Dict, Any
from datetime import datetime

# Configure module logger
logger = logging.getLogger(__name__)


class GreetingError(Exception):
    """Base exception for greeting-related errors."""
    pass


class InvalidNameError(GreetingError):
    """Raised when an invalid name is provided."""
    pass


def validate_name(name: str) -> None:
    """Validate that name is a non-empty string.

    Args:
        name: Name to validate

    Raises:
        InvalidNameError: If name is invalid
    """
    if not isinstance(name, str):
        raise InvalidNameError(f"Name must be a string, got {type(name).__name__}")

    if not name or not name.strip():
        raise InvalidNameError("Name cannot be empty or whitespace")

    if len(name) > 100:
        raise InvalidNameError(f"Name too long (max 100 characters), got {len(name)}")


def greet(name: str, formal: bool = False) -> str:
    """Generate a greeting message for the given name.

    Args:
        name: Name of the person to greet
        formal: Whether to use formal greeting (default: False)

    Returns:
        Formatted greeting message

    Raises:
        InvalidNameError: If name is invalid

    Examples:
        >>> greet("Alice")
        'Hello, Alice!'
        >>> greet("Bob", formal=True)
        'Good day, Bob. Welcome!'
    """
    validate_name(name)

    name = name.strip()

    if formal:
        greeting = f"Good day, {name}. Welcome!"
    else:
        greeting = f"Hello, {name}!"

    logger.debug(f"Generated greeting: {greeting}")
    return greeting


def greet_with_time(name: str, hour: Optional[int] = None) -> str:
    """Generate a time-appropriate greeting message.

    Args:
        name: Name of the person to greet
        hour: Hour of day (0-23). If None, uses current time

    Returns:
        Time-appropriate greeting message

    Raises:
        InvalidNameError: If name is invalid
        ValueError: If hour is out of range

    Examples:
        >>> greet_with_time("Alice", hour=9)
        'Good morning, Alice!'
        >>> greet_with_time("Bob", hour=14)
        'Good afternoon, Bob!'
        >>> greet_with_time("Charlie", hour=20)
        'Good evening, Charlie!'
    """
    validate_name(name)

    if hour is None:
        hour = datetime.now().hour

    if not isinstance(hour, int) or hour < 0 or hour > 23:
        raise ValueError(f"Hour must be between 0 and 23, got {hour}")

    name = name.strip()

    if 5 <= hour < 12:
        time_greeting = "Good morning"
    elif 12 <= hour < 17:
        time_greeting = "Good afternoon"
    elif 17 <= hour < 22:
        time_greeting = "Good evening"
    else:
        time_greeting = "Good night"

    greeting = f"{time_greeting}, {name}!"
    logger.debug(f"Generated time-based greeting for hour {hour}: {greeting}")
    return greeting


def create_greeting_card(name: str, message: Optional[str] = None) -> Dict[str, Any]:
    """Create a structured greeting card with metadata.

    Args:
        name: Name of the recipient
        message: Custom message (optional)

    Returns:
        Dictionary containing greeting card data:
            - recipient: Recipient name
            - message: Greeting message
            - timestamp: Creation timestamp
            - formal: Whether greeting is formal

    Raises:
        InvalidNameError: If name is invalid

    Examples:
        >>> card = create_greeting_card("Alice")
        >>> card['recipient']
        'Alice'
        >>> 'message' in card
        True
    """
    validate_name(name)

    name = name.strip()

    if message is None:
        message = greet_with_time(name)

    card = {
        "recipient": name,
        "message": message,
        "timestamp": datetime.now().isoformat(),
        "formal": "Good day" in message or "Welcome" in message,
    }

    logger.info(f"Created greeting card for {name}")
    return card


def main() -> None:
    """Main function demonstrating module usage."""
    # Configure logging for standalone execution
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )

    try:
        # Basic greeting
        print(greet("World"))
        print(greet("Enterprise User", formal=True))

        # Time-based greeting
        print(greet_with_time("Morning Person", hour=9))
        print(greet_with_time("Night Owl", hour=23))

        # Greeting card
        card = create_greeting_card("Valued Customer")
        print(f"\nGreeting Card:")
        print(f"  Recipient: {card['recipient']}")
        print(f"  Message: {card['message']}")
        print(f"  Timestamp: {card['timestamp']}")
        print(f"  Formal: {card['formal']}")

        logger.info("Hello World demonstration completed successfully")

    except GreetingError as e:
        logger.error(f"Greeting error: {str(e)}")
        print(f"Error: {str(e)}")
    except Exception as e:
        logger.exception("Unexpected error in main")
        print(f"Unexpected error: {str(e)}")


if __name__ == "__main__":
    main()