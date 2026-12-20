import unittest
from itertools import product

from vacuum_simulation import simulate


class VacuumSimulationTests(unittest.TestCase):
    def test_all_initial_states(self):
        for left, right, start in product(("clean", "dirty"), ("clean", "dirty"), ("A", "B")):
            rooms = {"A": left, "B": right}
            with self.subTest(rooms=rooms, start=start):
                original = rooms.copy()
                final, actions = simulate(rooms, start)
                self.assertEqual(final, {"A": "clean", "B": "clean"})
                self.assertEqual(rooms, original)
                self.assertLessEqual(len(actions), 3)
                self.assertEqual(sum(action.startswith("SUCK ") for action in actions),
                                 list(original.values()).count("dirty"))

    def test_expected_default_trace(self):
        _, actions = simulate({"A": "dirty", "B": "dirty"})
        self.assertEqual(actions, ["SUCK A", "MOVE B", "SUCK B"])

    def test_clean_start_needs_no_actions(self):
        _, actions = simulate({"A": "clean", "B": "clean"})
        self.assertEqual(actions, [])

    def test_invalid_inputs(self):
        for rooms, start in (({"A": "dirty"}, "A"),
                             ({"A": "unknown", "B": "clean"}, "A"),
                             ({"A": "clean", "B": "clean"}, "C")):
            with self.subTest(rooms=rooms, start=start):
                with self.assertRaises(ValueError):
                    simulate(rooms, start)


if __name__ == "__main__":
    unittest.main()
