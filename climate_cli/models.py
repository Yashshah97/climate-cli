"""
Data models for temperature and CO2 time series data.

This module defines classes for representing temperature and CO2 data points,
as well as a class to represent a collection of these data points.
"""

from datetime import datetime

class DataPoint:
    """
    Represents a single data point in the time series.

    Attributes:
        timestamp (datetime): The date and time at which the measurement was taken.
        value (float): The measured temperature or CO2 level.
    """

    def __init__(self, timestamp: datetime, value: float):
        self.timestamp = timestamp
        self.value = value

class TimeSeries:
    """
    Represents a collection of data points in the time series.

    Attributes:
        data_points (list[DataPoint]): The list of data points.
    """

    def __init__(self):
        self.data_points = []

    def add_data_point(self, data_point: DataPoint) -> None:
        """
        Adds a new data point to the collection.

        Args:
            data_point (DataPoint): The data point to add.
        """
        self.data_points.append(data_point)
