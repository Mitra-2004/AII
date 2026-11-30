import itertools
import unittest
from examples.vacuum_scenarios import simulate

class VacuumScenariosTest(unittest.TestCase):
    def test_all_initial_states(self):
        for a, b, location in itertools.product(("clean", "dirty"), ("clean", "dirty"), ("A", "B")):
            rooms = {"A": a, "B": b}
            with self.subTest(rooms=rooms, location=location):
                actions, final = simulate(rooms, location)
                self.assertEqual(final, {"A": "clean", "B": "clean"})
                self.assertEqual(rooms, {"A": a, "B": b})
                self.assertEqual(sum(action == "SUCK" for action, _ in actions), list(rooms.values()).count("dirty"))
                self.assertLessEqual(len(actions), 3)
    def test_invalid_location(self):
        with self.assertRaises(ValueError):
            simulate({"A": "clean", "B": "dirty"}, "C")
