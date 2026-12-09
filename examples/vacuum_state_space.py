"""Explore every static two-room initial state with perfect sensing."""
from itertools import product


def simulate(a_dirty, b_dirty, start):
    dirty = [a_dirty, b_dirty]
    position = start
    actions = []
    while any(dirty):
        if dirty[position]:
            dirty[position] = False
            actions.append(("SUCK", position))
        else:
            position = 1 - position
            actions.append(("MOVE", position))
    return actions


if __name__ == "__main__":
    for a, b, start in product((False, True), (False, True), (0, 1)):
        actions = simulate(a, b, start)
        assert len(actions) <= 3
        assert sum(action == "SUCK" for action, _ in actions) == a + b
        print(a, b, start, actions)
