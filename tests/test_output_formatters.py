"""Smoke tests for output_formatters."""
import unittest

from climate_cli import output_formatters


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(output_formatters, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(output_formatters) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
