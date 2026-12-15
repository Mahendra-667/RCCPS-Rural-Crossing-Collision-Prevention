import unittest
from src.risk_prediction import kmh_to_mps, time_to_conflict, stopping_distance, intervals_overlap

class RiskPredictionTests(unittest.TestCase):
    def test_speed_conversion(self): self.assertAlmostEqual(kmh_to_mps(36),10.0)
    def test_ttc(self): self.assertAlmostEqual(time_to_conflict(50,10),5.0)
    def test_stationary(self): self.assertIsNone(time_to_conflict(50,0))
    def test_stopping_distance_positive(self): self.assertGreater(stopping_distance(15),0)
    def test_overlap(self):
        self.assertTrue(intervals_overlap((1,4),(3,5)))
        self.assertFalse(intervals_overlap((1,2),(3,4)))

if __name__ == "__main__": unittest.main()
