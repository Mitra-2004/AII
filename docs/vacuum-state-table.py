"""Reference model for all four static two-room initial states."""
from itertools import product


def simulate(a, b):
    rooms = [a, b]
    position = 0
    actions = []
    while any(rooms):
        if rooms[position]:
            rooms[position] = False
            actions.append('SUCK')
        else:
            position = 1 - position
            actions.append('MOVE')
    return actions


if __name__ == '__main__':
    for a, b in product((False, True), repeat=2):
        actions = simulate(a, b)
        assert len(actions) <= 3
        print(a, b, actions)
