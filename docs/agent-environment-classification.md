# Environment assumptions

The two-room vacuum example has a discrete state space, deterministic actions and a static environment. Its global stopping condition assumes access to both room states, even if the movement rule only consults the current room. With noisy dirt sensors or dirt appearing between actions, the same stopping condition and action policy would need reconsideration.
