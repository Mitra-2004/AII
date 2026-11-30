"""Pure two-room simulation for exploring initial states."""
def simulate(rooms, location):
    if set(rooms) != {"A", "B"} or location not in rooms:
        raise ValueError("Expected rooms A and B and a valid location")
    if any(status not in {"dirty", "clean"} for status in rooms.values()):
        raise ValueError("Invalid room status")
    rooms = dict(rooms)
    actions = []
    while "dirty" in rooms.values():
        if rooms[location] == "dirty":
            rooms[location] = "clean"
            actions.append(("SUCK", location))
        else:
            location = "B" if location == "A" else "A"
            actions.append(("MOVE", location))
    return actions, rooms
