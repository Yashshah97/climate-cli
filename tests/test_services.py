import unittest
from climate_cli import services

class TestServicesModule(unittest.TestCase):
    def test_process_temperature_data(self):
        data = [("2022-01-01", 10), ("2022-01-02", 20)]
        expected_output = [("2022-01-01", "10°C"), ("2022-01-02", "20°C")]
        self.assertEqual(services.process_temperature_data(data), expected_output)

    def test_process_co2_data(self):
        data = [("2022-01-01", 400), ("2022-01-02", 410)]
        expected_output = [("2022-01-01", "400 ppm"), ("2022-01-02", "410 ppm")]
        self.assertEqual(services.process_co2_data(data), expected_output)

    def test_extract_date(self):
        date_str = "2022-01-01"
        self.assertIsInstance(services.extract_date(date_str), datetime)

    def test_validate_date(self):
        date_str = "2022-01-01"
        self.assertTrue(services.validate_date(date_str))
        invalid_date_str = "Invalid Date"
        self.assertFalse(services.validate_date(invalid_date_str))

    def test_validate_data(self):
        data = [("2022-01-01", 10), ("2022-01-02", 20)]
        self.assertTrue(services.validate_data(data))
        invalid_data = [("Invalid Date", 10), ("2022-01-02", 20)]
        self.assertFalse(services.validate_data(invalid_data))

    def test_filter_data(self):
        data = [("2022-01-01", 10), ("2022-01-15", 20)]
        filtered_data = services.filter_data(data, start_date="2022-01-05")
        expected_output = [("2022-01-05", 10), ("2022-01-15", 20)]
        self.assertEqual(filtered_data, expected_output)

if __name__ == "__main__":
    unittest.main()
