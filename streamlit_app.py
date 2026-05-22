"""Main Streamlit application following enterprise-level coding standards.

Provides an interactive web interface for mathematical operations and
statistical analysis with proper error handling and user feedback.
"""

import streamlit as st
import pandas as pd
import numpy as np
from typing import List, Union
import logging

from config import active_config
import math as math_utils
from utils.helpers import format_number, validate_input_range

# Configure logging
logging.basicConfig(
    level=getattr(logging, active_config.LOG_LEVEL),
    format=active_config.LOG_FORMAT
)
logger = logging.getLogger(__name__)


def initialize_session_state() -> None:
    """Initialize Streamlit session state variables."""
    if "calculation_history" not in st.session_state:
        st.session_state.calculation_history = []
    if "statistics_data" not in st.session_state:
        st.session_state.statistics_data = []


def render_header() -> None:
    """Render application header with branding and configuration info."""
    st.set_page_config(
        page_title=active_config.APP_NAME,
        page_icon="🧮",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    st.title(f"🧮 {active_config.APP_NAME}")
    st.markdown(f"**Version:** {active_config.VERSION}")
    st.markdown("---")


def render_calculator_section() -> None:
    """Render interactive calculator interface."""
    st.header("📊 Calculator")

    col1, col2 = st.columns(2)

    with col1:
        operation = st.selectbox(
            "Select Operation",
            ["Add", "Subtract", "Multiply", "Divide", "Power", "Percentage"],
            help="Choose the mathematical operation to perform"
        )

    with col2:
        st.write("")  # Spacing

    # Input fields
    col_a, col_b = st.columns(2)

    with col_a:
        input_a = st.number_input(
            "First Number (a)",
            value=0.0,
            format="%f",
            help="Enter the first operand"
        )

    with col_b:
        if operation == "Power":
            label = "Exponent (b)"
        elif operation == "Percentage":
            label = "Total (b)"
        else:
            label = "Second Number (b)"

        input_b = st.number_input(
            label,
            value=0.0 if operation != "Divide" else 1.0,
            format="%f",
            help="Enter the second operand"
        )

    # Calculate button
    if st.button("Calculate", type="primary", use_container_width=True):
        try:
            result = None
            operation_symbol = ""

            if operation == "Add":
                result = math_utils.add(input_a, input_b)
                operation_symbol = "+"
            elif operation == "Subtract":
                result = math_utils.subtract(input_a, input_b)
                operation_symbol = "-"
            elif operation == "Multiply":
                result = math_utils.multiply(input_a, input_b)
                operation_symbol = "×"
            elif operation == "Divide":
                result = math_utils.divide(input_a, input_b)
                operation_symbol = "÷"
            elif operation == "Power":
                result = math_utils.power(input_a, input_b)
                operation_symbol = "^"
            elif operation == "Percentage":
                result = math_utils.percentage(input_a, input_b)
                operation_symbol = "% of"

            # Display result
            st.success(f"**Result:** {format_number(input_a)} {operation_symbol} {format_number(input_b)} = **{format_number(result)}**")

            # Add to history
            st.session_state.calculation_history.append({
                "operation": operation,
                "a": input_a,
                "b": input_b,
                "result": result
            })

            logger.info(f"Calculation performed: {operation}({input_a}, {input_b}) = {result}")

        except math_utils.DivisionByZeroError as e:
            st.error(f"❌ Error: {str(e)}")
            logger.error(f"Division by zero attempted: {input_a} / {input_b}")
        except math_utils.InvalidInputError as e:
            st.error(f"❌ Invalid Input: {str(e)}")
            logger.error(f"Invalid input error: {str(e)}")
        except Exception as e:
            st.error(f"❌ Unexpected error: {str(e)}")
            logger.exception("Unexpected error in calculator")


def render_statistics_section() -> None:
    """Render statistical analysis interface."""
    if not active_config.ENABLE_STATISTICS:
        return

    st.header("📈 Statistical Analysis")

    # Input method selection
    input_method = st.radio(
        "Input Method",
        ["Manual Entry", "Generate Random"],
        horizontal=True
    )

    numbers: List[Union[int, float]] = []

    if input_method == "Manual Entry":
        numbers_input = st.text_area(
            "Enter numbers (comma-separated)",
            placeholder="1, 2, 3, 4, 5",
            help="Enter numeric values separated by commas"
        )

        if numbers_input:
            try:
                numbers = [float(x.strip()) for x in numbers_input.split(",") if x.strip()]
            except ValueError as e:
                st.error(f"❌ Invalid number format: {str(e)}")
                return

    else:  # Generate Random
        col1, col2, col3 = st.columns(3)

        with col1:
            count = st.number_input(
                "Count",
                min_value=2,
                max_value=1000,
                value=10,
                help="Number of random values to generate"
            )

        with col2:
            min_val = st.number_input(
                "Min Value",
                value=0.0,
                help="Minimum value for random generation"
            )

        with col3:
            max_val = st.number_input(
                "Max Value",
                value=100.0,
                help="Maximum value for random generation"
            )

        if st.button("Generate", use_container_width=True):
            if max_val <= min_val:
                st.error("❌ Max value must be greater than min value")
                return

            numbers = np.random.uniform(min_val, max_val, count).tolist()
            st.session_state.statistics_data = numbers
            st.success(f"✅ Generated {count} random numbers")

        if "statistics_data" in st.session_state and st.session_state.statistics_data:
            numbers = st.session_state.statistics_data

    # Calculate and display statistics
    if numbers and len(numbers) > 0:
        try:
            validate_input_range(len(numbers), active_config.MIN_INPUT_SIZE, active_config.MAX_INPUT_SIZE)

            stats = math_utils.calculate_statistics(numbers)

            # Display statistics in columns
            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric("Mean", format_number(stats["mean"]))
                st.metric("Median", format_number(stats["median"]))

            with col2:
                st.metric("Std Dev", format_number(stats["std_dev"]))
                st.metric("Count", stats["count"])

            with col3:
                st.metric("Min", format_number(stats["min"]))
                st.metric("Max", format_number(stats["max"]))

            # Visualization
            if active_config.ENABLE_VISUALIZATION:
                st.subheader("Data Visualization")

                # Create DataFrame for visualization
                df = pd.DataFrame({"Value": numbers})

                # Histogram
                st.bar_chart(df["Value"].value_counts().sort_index())

                # Line chart
                st.line_chart(df)

            logger.info(f"Statistics calculated for {len(numbers)} numbers")

        except ValueError as e:
            st.error(f"❌ Validation Error: {str(e)}")
            logger.error(f"Validation error: {str(e)}")
        except math_utils.InvalidInputError as e:
            st.error(f"❌ Invalid Input: {str(e)}")
            logger.error(f"Invalid input error: {str(e)}")
        except Exception as e:
            st.error(f"❌ Unexpected error: {str(e)}")
            logger.exception("Unexpected error in statistics")


def render_history_sidebar() -> None:
    """Render calculation history in sidebar."""
    with st.sidebar:
        st.header("📜 Calculation History")

        if st.session_state.calculation_history:
            for i, calc in enumerate(reversed(st.session_state.calculation_history[-10:])):
                st.text(f"{calc['operation']}: {calc['a']} & {calc['b']} = {calc['result']}")

            if st.button("Clear History", use_container_width=True):
                st.session_state.calculation_history = []
                st.rerun()
        else:
            st.info("No calculations yet")

        # Configuration display
        st.markdown("---")
        st.subheader("⚙️ Configuration")
        st.text(f"Debug Mode: {active_config.DEBUG_MODE}")
        st.text(f"Log Level: {active_config.LOG_LEVEL}")
        st.text(f"Statistics: {active_config.ENABLE_STATISTICS}")
        st.text(f"Visualization: {active_config.ENABLE_VISUALIZATION}")


def main() -> None:
    """Main application entry point."""
    try:
        initialize_session_state()
        render_header()
        render_calculator_section()

        st.markdown("---")

        render_statistics_section()
        render_history_sidebar()

        logger.info("Application rendered successfully")

    except Exception as e:
        st.error(f"❌ Application Error: {str(e)}")
        logger.exception("Critical application error")


if __name__ == "__main__":
    main()