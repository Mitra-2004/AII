# Vacuum agent trace

| Step | Location | A | B | Action |
|---|---|---|---|---|
| 1 | A | Dirty | Dirty | Suck |
| 2 | A | Clean | Dirty | Move right |
| 3 | B | Clean | Dirty | Suck |
| End | B | Clean | Clean | Stop |

The final stop requires knowing both rooms are clean. A strictly local agent cannot infer that from its current percept alone; it needs memory, a global signal or a different stopping rule. This example assumes no new dirt appears.
