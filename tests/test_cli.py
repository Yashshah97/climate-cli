import unittest
from datetime import date
from climate_cli import cli

class TestCli(unittest.TestCase):
    def test_create_parser(self):
        parser = cli.create_parser()
        self.assertIsInstance(parser, argparse.ArgumentParser)

    def test_temp_subparser(self):
        temp_parser = cli.create_parser().parse_args(['temp']).subparsers.choices['temp']
        self.assertEqual(temp_parser.prog, 'climate_cli temp')
        self.assertEqual(temp_parser.description, 'Temperature data')

    def test_co2_subparser(self):
        co2_parser = cli.create_parser().parse_args(['co2']).subparsers.choices['co2']
        self.assertEqual(co2_parser.prog, 'climate_cli co2')
        self.assertEqual(co2_parser.description, 'CO2 data')

    def test_main(self):
        with unittest.mock.patch('builtins.print'):
            cli.main()

if __name__ == '__main__':
    unittest.main()
