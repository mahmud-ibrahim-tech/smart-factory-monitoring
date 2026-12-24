import unittest
from main import check_temperature, read_sensors

class TestMonitoring(unittest.TestCase):

    def test_normal(self):
        self.assertEqual(check_temperature(69), "NORMAL")

    def test_warning(self):
        self.assertEqual(check_temperature(70), "WARNING")

    def test_critical(self):
        self.assertEqual(check_temperature(90), "CRITICAL")

    def test_sensors(self):
        readings = read_sensors()
        self.assertEqual(len(readings), 4)

        for temperature in readings.values():
            self.assertTrue(30 <= temperature <= 100)

if __name__ == "__main__":
    unittest.main()