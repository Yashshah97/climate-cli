"""
Data repository classes for loading and storing climate data.

This module defines abstract base classes for repositories that load and store
climate data. Concrete implementations should subclass these classes.
"""

from abc import ABC, abstractmethod


class ClimateRepository(ABC):
    """Abstract base class for climate data repositories."""

    @abstractmethod
    def load(self, filename: str) -> list[tuple[float, float]]:
        """
        Load climate data from a file.

        Args:
            filename: Path to the file containing the climate data.

        Returns:
            A list of tuples, where each tuple contains a timestamp and a value.
        """

    @abstractmethod
    def store(self, data: list[tuple[float, float]]) -> None:
        """
        Store climate data in a file.

        Args:
            data: A list of tuples, where each tuple contains a timestamp and a value.
        """


class InMemoryClimateRepository(ClimateRepository):
    """In-memory climate repository."""

    def __init__(self) -> None:
        self.data = []

    def load(self, filename: str) -> list[tuple[float, float]]:
        # For demonstration purposes only; real implementation would read from file
        return self.data

    def store(self, data: list[tuple[float, float]]) -> None:
        self.data = data


class FileClimateRepository(ClimateRepository):
    """File-based climate repository."""

    def __init__(self, filename: str) -> None:
        self.filename = filename
        self.data = []

    def load(self, _filename: str) -> list[tuple[float, float]]:
        # For demonstration purposes only; real implementation would read from file
        return self.data

    def store(self, data: list[tuple[float, float]]) -> None:
        self.data = data


class MemoryFileClimateRepository(FileClimateRepository):
    """In-memory file-based climate repository."""

    def __init__(self) -> None:
        super().__init__("memory_file")
