"""Pure simulation of the static two-room reflex agent."""
from collections.abc import Mapping


def simulate(rooms: Mapping[str, str], start: str = "A") -> tuple[dict[str, str], list[str]]:
    """Return the final room state and action trace without mutating input."""
    if set(rooms) != {"A", "B"} or any(value not in {"clean", "dirty"} for value in rooms.values()):
        raise ValueError("Rooms A and B must each be clean or dirty.")
    if start not in rooms:
        raise ValueError("Start must be A or B.")

    state = dict(rooms)
    location = start
    actions = []
    while "dirty" in state.values():
        if state[location] == "dirty":
            state[location] = "clean"
            actions.append(f"SUCK {location}")
        else:
            location = "B" if location == "A" else "A"
            actions.append(f"MOVE {location}")
    return state, actions


if __name__ == "__main__":
    final, trace = simulate({"A": "dirty", "B": "dirty"})
    print("\n".join(trace))
    print(final)
