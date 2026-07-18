"""
Rich terminal output formatters and renderers for the Climate CLI.

This module defines a set of functions that format temperature and CO2 time series data
for display in the terminal. These functions use only the Python standard library.
"""

from typing import Dict, List

def format_temperature_data(data: Dict[str, float]) -> str:
    """
    Format temperature data as a string for display in the terminal.

    Args:
        data (Dict[str, float]): A dictionary of temperature readings with timestamps
            as keys and temperatures as values.

    Returns:
        str: The formatted temperature data as a string.
    """
    output = "Temperature Data:\n"
    for timestamp, temp in data.items():
        output += f"{timestamp}: {temp:.2f}°C\n"
    return output

def format_co2_data(data: Dict[str, float]) -> str:
    """
    Format CO2 data as a string for display in the terminal.

    Args:
        data (Dict[str, float]): A dictionary of CO2 readings with timestamps
            as keys and CO2 levels as values.

    Returns:
        str: The formatted CO2 data as a string.
    """
    output = "CO2 Data:\n"
    for timestamp, co2 in data.items():
        output += f"{timestamp}: {co2:.2f} ppm\n"
    return output

def render_data(data: Dict[str, List[float]], title: str) -> str:
    """
    Render temperature or CO2 time series data as a string for display in the terminal.

    Args:
        data (Dict[str, List[float]]): A dictionary of time series data with timestamps
            as keys and lists of values as values.
        title (str): The title to display above the data.

    Returns:
        str: The formatted data as a string.
    """
    output = f"{title}\n"
    for timestamp, values in data.items():
        output += f"{timestamp}: {', '.join(f'{value:.2f}' for value in values)}\n"
    return output
