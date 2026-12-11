"""Standalone two-room static vacuum simulation; run directly for tests."""
import itertools
import unittest

def clean_rooms(dirty, position, limit=3):
    state = list(dirty)
    if len(state) != 2 or position not in (0, 1) or limit < 0:
        raise ValueError("Expected two rooms, valid position and nonnegative limit")
    actions = []
    while any(state) and len(actions) < limit:
        if state[position]:
            state[position] = False
            actions.append("SUCK")
        else:
            position = 1 - position
            actions.append("MOVE")
    return tuple(state), actions

class VacuumTests(unittest.TestCase):
    def test_all_initial_states(self):
        for state in itertools.product((False, True), repeat=2):
            for position in (0, 1):
                final, actions = clean_rooms(state, position)
                self.assertFalse(any(final))
                self.assertLessEqual(len(actions), 3)

    def test_limit(self):
        final, actions = clean_rooms((True, True), 0, 1)
        self.assertTrue(any(final))
        self.assertEqual(actions, ["SUCK"])

if __name__ == "__main__":
    unittest.main()
