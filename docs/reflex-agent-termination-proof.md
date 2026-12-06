# Termination in the static two-room environment

Assume no new dirt, reliable sensing and successful movement between rooms. If both rooms are dirty, cleaning the starting room, moving once and cleaning the other room leaves both clean. If only the other room is dirty, movement and cleaning suffice. If neither is dirty, the global stopping condition is already true.

Thus at most three actions are needed under these assumptions, regardless of starting room. This is a reasoning exercise for the model described in the README, not an empirical test of alternate initial states.
