"""Application configuration module.

Provides centralized configuration management with environment variable support.
Follows enterprise patterns for configuration hierarchy and validation.
"""

import os
from typing import Any, Dict
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Config:
    """Base configuration class with common settings."""

    # Application settings
    APP_NAME: str = os.getenv("APP_NAME", "Streamlit Enterprise App")
    VERSION: str = "1.0.0"
    DEBUG_MODE: bool = os.getenv("DEBUG_MODE", "False").lower() == "true"

    # Logging configuration
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    LOG_FORMAT: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

    # Streamlit configuration
    STREAMLIT_SERVER_PORT: int = int(os.getenv("STREAMLIT_SERVER_PORT", "8501"))
    STREAMLIT_SERVER_ADDRESS: str = os.getenv("STREAMLIT_SERVER_ADDRESS", "localhost")

    # Feature flags
    ENABLE_STATISTICS: bool = os.getenv("ENABLE_STATISTICS", "True").lower() == "true"
    ENABLE_VISUALIZATION: bool = os.getenv("ENABLE_VISUALIZATION", "True").lower() == "true"

    # Data validation settings
    MAX_INPUT_SIZE: int = int(os.getenv("MAX_INPUT_SIZE", "1000"))
    MIN_INPUT_SIZE: int = int(os.getenv("MIN_INPUT_SIZE", "1"))

    @classmethod
    def get_config(cls) -> Dict[str, Any]:
        """Return configuration as dictionary.

        Returns:
            Dict[str, Any]: Configuration key-value pairs
        """
        return {
            key: value
            for key, value in cls.__dict__.items()
            if not key.startswith("_") and not callable(value)
        }

    @classmethod
    def validate(cls) -> bool:
        """Validate configuration settings.

        Returns:
            bool: True if configuration is valid

        Raises:
            ValueError: If configuration is invalid
        """
        if cls.MAX_INPUT_SIZE <= cls.MIN_INPUT_SIZE:
            raise ValueError(
                f"MAX_INPUT_SIZE ({cls.MAX_INPUT_SIZE}) must be greater than "
                f"MIN_INPUT_SIZE ({cls.MIN_INPUT_SIZE})"
            )

        if cls.STREAMLIT_SERVER_PORT < 1024 or cls.STREAMLIT_SERVER_PORT > 65535:
            raise ValueError(
                f"STREAMLIT_SERVER_PORT ({cls.STREAMLIT_SERVER_PORT}) must be "
                f"between 1024 and 65535"
            )

        return True


class DevelopmentConfig(Config):
    """Development environment configuration."""

    DEBUG_MODE: bool = True
    LOG_LEVEL: str = "DEBUG"


class ProductionConfig(Config):
    """Production environment configuration."""

    DEBUG_MODE: bool = False
    LOG_LEVEL: str = "WARNING"


# Environment-based configuration selection
ENVIRONMENT = os.getenv("ENVIRONMENT", "development").lower()

if ENVIRONMENT == "production":
    active_config = ProductionConfig
elif ENVIRONMENT == "development":
    active_config = DevelopmentConfig
else:
    active_config = Config

# Validate configuration on module load
active_config.validate()