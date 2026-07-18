import unittest
from climate_cli import tests

class TestTestModule(unittest.TestCase):
    def test_test_module_exists(self):
        self.assertTrue(hasattr(tests, 'TestClimateCLI'))

    def test_test_class_exists(self):
        self.assertTrue(issubclass(getattr(tests, 'TestClimateCLI'), unittest.TestCase))

    def test_test_methods_exist(self):
        methods = ['test_help', 'test_subcommand', 'test_invalid_subcommand']
        for method in methods:
            self.assertTrue(hasattr(getattr(tests, 'TestClimateCLI'), method))

if __name__ == '__main__':
    unittest.main()
