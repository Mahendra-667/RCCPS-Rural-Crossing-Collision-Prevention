import unittest
from src.models import Vehicle, CrossingUser, SensorStatus
from src.warning_controller import assess_risk

class WarningControllerTests(unittest.TestCase):
    def test_missing_radar_degraded(self):
        r=assess_risk(Vehicle(60,50),CrossingUser("pedestrian",5),SensorStatus(radar_available=False))
        self.assertEqual(r.state,"DEGRADED")
    def test_missing_crossing_sensor_degraded(self):
        r=assess_risk(Vehicle(60,50),CrossingUser("unknown",0,False),SensorStatus(crossing_sensor_available=False))
        self.assertEqual(r.state,"DEGRADED")
    def test_occupied_crossing_not_normal(self):
        r=assess_risk(Vehicle(70,35),CrossingUser("pedestrian",7,True))
        self.assertIn(r.state,("CAUTION","HIGH_RISK"))
    def test_comm_loss_fallback(self):
        r=assess_risk(Vehicle(50,80),CrossingUser("pedestrian",5,True),SensorStatus(communication_available=False))
        self.assertIn("Roadside link unavailable",r.onboard_warning)

if __name__ == "__main__": unittest.main()
