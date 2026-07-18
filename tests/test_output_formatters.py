import unittest
from climate_cli import output_formatters

class TestOutputFormatters(unittest.TestCase):

    def test_format_temperature_data(self):
        data = {'2022-01-01': 20.0, '2022-01-02': 21.5}
        self.assertEqual(output_formatters.format_temperature_data(data),
                         "Temperature Data:\n2022-01-01: 20.00°C\n2022-01-02: 21.50°C")

    def test_format_co2_data(self):
        data = {'2022-01-01': 400.0, '2022-01-02': 405.5}
        self.assertEqual(output_formatters.format_co2_data(data),
                         "CO2 Data:\n2022-01-01: 400.00 ppm\n2022-01-02: 405.50 ppm")

    def test_render_data(self):
        data = {'2022-01-01': [20.0, 21.5], '2022-01-02': [22.0, 23.5]}
        self.assertEqual(output_formatters.render_data(data, "Temperature Data"),
                         "Temperature Data\n2022-01-01: 20.00, 21.50\n2022-01-02: 22.00, 23.50")

if __name__ == '__main__':
    unittest.main()
