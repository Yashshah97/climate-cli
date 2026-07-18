import unittest
from datetime import datetime
from climate_cli import models

class TestDataPoint(unittest.TestCase):
    def test_init(self):
        timestamp = datetime(2022, 1, 1)
        value = 25.0
        data_point = models.DataPoint(timestamp, value)
        self.assertEqual(data_point.timestamp, timestamp)
        self.assertEqual(data_point.value, value)

class TestTimeSeries(unittest.TestCase):
    def test_init(self):
        time_series = models.TimeSeries()
        self.assertEqual(time_series.data_points, [])

    def test_add_data_point(self):
        time_series = models.TimeSeries()
        data_point = models.DataPoint(datetime(2022, 1, 1), 25.0)
        time_series.add_data_point(data_point)
        self.assertEqual(len(time_series.data_points), 1)

if __name__ == '__main__':
    unittest.main()
