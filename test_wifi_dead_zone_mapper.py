import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import unittest
from main import analyse, load_survey


class TestWifiDeadZoneMapper(unittest.TestCase):
    def test_dead_zone_room(self):
        rows = [{"room": "Server Room", "signal_dbm": -88},
                {"room": "Server Room", "signal_dbm": -91}]
        item = analyse(rows)[0]
        self.assertEqual(item["verdict"], "DEAD ZONE")
        self.assertEqual(item["worst"], -91)
        self.assertEqual(item["dead"], 2)

    def test_weak_room(self):
        rows = [{"room": "Meeting Room A", "signal_dbm": -71},
                {"room": "Meeting Room A", "signal_dbm": -79}]
        item = analyse(rows)[0]
        self.assertEqual(item["verdict"], "WEAK")
        self.assertEqual(item["dead"], 1)

    def test_ok_room(self):
        rows = [{"room": "Office North", "signal_dbm": -63},
                {"room": "Office North", "signal_dbm": -66}]
        item = analyse(rows)[0]
        self.assertEqual(item["verdict"], "OK")
        self.assertEqual(item["dead"], 0)

    def test_boundary_minus_80_is_dead_zone(self):
        rows = [{"room": "Edge", "signal_dbm": -80}]
        self.assertEqual(analyse(rows)[0]["verdict"], "DEAD ZONE")

    def test_rooms_sorted_worst_first(self):
        rows = [{"room": "Good", "signal_dbm": -60},
                {"room": "Bad", "signal_dbm": -90}]
        rooms = [item["room"] for item in analyse(rows)]
        self.assertEqual(rooms, ["Bad", "Good"])

    def test_invalid_signal_row_skipped(self):
        import tempfile
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as f:
            f.write("room,access_point,signal_dbm\nGood,AP-01,-60\nBad,AP-01,xx\n")
            path = f.name
        rows, skipped = load_survey(path)
        self.assertEqual(len(rows), 1)
        self.assertEqual(skipped, 1)
        os.unlink(path)


if __name__ == "__main__":
    unittest.main()
