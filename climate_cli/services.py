"""
Climate CLI Services Module
==========================

This module contains business logic services for processing and manipulating climate-related data.

Services
--------

* `process_temperature_data`: Process temperature time series data.
* `process_co2_data`: Process CO2 concentration time series data.
"""

import re
from datetime import datetime

def process_temperature_data(data):
    """
    Process temperature time series data.

    Args:
        data (list): List of tuples containing date and temperature values.

    Returns:
        list: Processed temperature data with added unit information.
    """
    processed_data = []
    for date, temp in data:
        processed_data.append((date, f"{temp}°C"))
    return processed_data

def process_co2_data(data):
    """
    Process CO2 concentration time series data.

    Args:
        data (list): List of tuples containing date and CO2 values.

    Returns:
        list: Processed CO2 data with added unit information.
    """
    processed_data = []
    for date, co2 in data:
        processed_data.append((date, f"{co2} ppm"))
    return processed_data

def extract_date(date_str):
    """
    Extract date from a string.

    Args:
        date_str (str): Date string in format "YYYY-MM-DD".

    Returns:
        datetime: Parsed date object.
    """
    return datetime.strptime(date_str, "%Y-%m-%d")

def validate_date(date_str):
    """
    Validate if the given date string is in correct format.

    Args:
        date_str (str): Date string to be validated.

    Returns:
        bool: True if date string is valid, False otherwise.
    """
    try:
        extract_date(date_str)
        return True
    except ValueError:
        return False

def validate_data(data):
    """
    Validate temperature and CO2 data.

    Args:
        data (list): List of tuples containing date and value pairs.

    Returns:
        bool: True if all dates are valid, False otherwise.
    """
    for date_str, _ in data:
        if not validate_date(date_str):
            return False
    return True

def filter_data(data, start_date=None, end_date=None):
    """
    Filter temperature and CO2 data based on given date range.

    Args:
        data (list): List of tuples containing date and value pairs.
        start_date (str): Start date for filtering (inclusive).
        end_date (str): End date for filtering (inclusive).

    Returns:
        list: Filtered data within the specified date range.
    """
    filtered_data = []
    if start_date is None and end_date is None:
        return data
    for date_str, _ in data:
        if start_date is not None and extract_date(date_str) < extract_date(start_date):
            continue
        if end_date is not None and extract_date(date_str) > extract_date(end_date):
            break
        filtered_data.append((date_str, _))
    return filtered_data

# Example usage:
data = [("2022-01-01", 10), ("2022-01-02", 20)]
processed_temp_data = process_temperature_data(data)
print(processed_temp_data)  # Output: [('2022-01-01', '10°C'), ('2022-01-02', '20°C')]
