import unittest
from weather import describe_weather

class TestWeather(unittest.TestCase):
    def test_describe_weather(self):
        self.assertEqual(describe_weather(35), "Hot")
        self.assertEqual(describe_weather(20), "Warm")
        self.assertEqual(describe_weather(5), "Cold")
        self.assertEqual(describe_weather(-10), "Freezing")
        self.assertEqual(describe_weather("hot"), "Error: Temperature must be a number")

if __name__ == "__main__":
    unittest.main()
