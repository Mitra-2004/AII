# Vacuum agent exercises

Use the two-room reflex agent in `p1.py` as a starting point. These are proposed exercises, not additional implemented features.

| Initial room | A | B | Expected number of cleaning actions |
|---|---|---|---:|
| A | dirty | dirty | 2 |
| A | clean | dirty | 1 |
| B | dirty | clean | 1 |
| B | clean | clean | 0 |

Trace the room, dirt state and action at each step. For the already-clean case, check the termination condition before choosing an action. Compare a performance measure of clean rooms alone with one that also penalizes movement. Discuss why a local sensor cannot directly establish that both rooms are clean without memory or additional observations.
