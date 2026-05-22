# Streamlit Enterprise Application

## Overview
Enterprise-grade Streamlit application demonstrating best practices for code organization, modularity, and maintainability.

## Features
- **Math Utilities**: Enterprise-level mathematical operations with proper error handling
- **Interactive UI**: Streamlit-based user interface following design best practices
- **Modular Architecture**: Clean separation of concerns with dedicated modules
- **Configuration Management**: Centralized configuration with environment variable support
- **Comprehensive Testing**: Unit tests with pytest framework

## Project Structure
```
.
├── requirements.txt          # Python dependencies
├── config.py                 # Application configuration
├── math.py                   # Mathematical utility functions
├── streamlit_app.py          # Main Streamlit application
├── hello_world.py            # Demo module
├── utils/                    # Utility package
│   ├── __init__.py
│   └── helpers.py            # Helper functions
└── tests/                    # Test suite
    └── test_math.py
```

## Installation

### Prerequisites
- Python 3.11 or higher
- pip package manager

### Setup

1. Clone the repository:
```bash
git clone https://github.com/smit-gandhi-itp/test-graph-workflow-1.git
cd test-graph-workflow-1
```

2. Create and activate virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create environment configuration (optional):
```bash
cp .env.example .env
# Edit .env with your configuration
```

## Usage

### Running the Application

```bash
streamlit run streamlit_app.py
```

The application will start on `http://localhost:8501` by default.

### Running Tests

```bash
pytest tests/ -v --cov=.
```

## Module Documentation

### math.py
Provides enterprise-level mathematical operations:
- `add(a, b)`: Addition with type validation
- `subtract(a, b)`: Subtraction with type validation
- `multiply(a, b)`: Multiplication with type validation
- `divide(a, b)`: Division with zero-check and error handling
- `calculate_statistics(numbers)`: Statistical analysis (mean, median, std dev)

### streamlit_app.py
Main application entry point with:
- Interactive calculator interface
- Statistical analysis tools
- Real-time data visualization
- Session state management

### hello_world.py
Demonstration module showcasing:
- Function documentation standards
- Error handling patterns
- Logging best practices

### utils/helpers.py
Utility functions for:
- Input validation
- Data formatting
- Common operations

## Configuration

Configuration is managed through `config.py` and supports environment variables:

- `APP_NAME`: Application name (default: "Streamlit Enterprise App")
- `DEBUG_MODE`: Enable debug logging (default: False)
- `LOG_LEVEL`: Logging level (default: "INFO")

## Development Guidelines

### Code Style
- Follow PEP 8 style guide
- Use type hints for function signatures
- Document all public functions with docstrings
- Maximum line length: 100 characters

### Testing
- Write unit tests for all business logic
- Maintain minimum 80% code coverage
- Use pytest fixtures for test data

### Error Handling
- Use specific exception types
- Provide meaningful error messages
- Log errors with appropriate severity

## Contributing

1. Create a feature branch from `main`
2. Implement changes with tests
3. Ensure all tests pass
4. Submit pull request with description

## License

MIT License - see LICENSE file for details

## Support

For issues or questions, please open a GitHub issue.