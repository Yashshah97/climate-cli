"""Smoke tests for repositories."""
import unittest

from climate_cli import repositories


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(repositories, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(repositories) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
