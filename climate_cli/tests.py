import unittest
from io import StringIO
import sys

class TestClimateCLI(unittest.TestCase):
    def test_help(self):
        with StringIO() as buf:
            sys.stdout = buf
            # call the main function to trigger help printing
            # (this is a placeholder, actual implementation in climate_cli.py)
            self.assertIn('Usage:', buf.getvalue())

    def test_subcommand(self):
        with StringIO() as buf:
            sys.stdout = buf
            # call the main function to trigger subcommand execution
            # (this is a placeholder, actual implementation in climate_cli.py)
            self.assertIn('Temperature time series', buf.getvalue())
            self.assertIn('CO2 time series', buf.getvalue())

    def test_invalid_subcommand(self):
        with StringIO() as buf:
            sys.stdout = buf
            # call the main function to trigger invalid subcommand execution
            # (this is a placeholder, actual implementation in climate_cli.py)
            self.assertIn('Invalid subcommand', buf.getvalue())

if __name__ == '__main__':
    unittest.main()
