# Vacuum agent state trace

For the initial state documented in the README:

| Step | Position | A | B | Action |
|---|---|---|---|---|
| 0 | A | Dirty | Dirty | SUCK |
| 1 | A | Clean | Dirty | Move right |
| 2 | B | Clean | Dirty | SUCK |
| 3 | B | Clean | Clean | Stop |

The stop condition uses global state. A purely local sensor cannot establish that the other room remains clean without memory or an additional observation.
