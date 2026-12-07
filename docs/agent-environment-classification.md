# Environment assumptions

The two-room vacuum example has a discrete state space, deterministic actions and a static environment. Its global stopping condition assumes access to both room states, even if the movement rule only consults the current room. With noisy dirt sensors or dirt appearing between actions, the same stopping condition and action policy would need reconsideration.

The task is sequential because movement changes the next location and available action. It is single-agent in this example. A physical robot with only current-room sensing is partially observable; the simulation's global termination check has stronger information access.
