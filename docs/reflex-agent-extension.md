# Extending the vacuum-agent exercise

A changing environment can make the original global-clean termination condition unreachable. For a simulation with new dirt, introduce a maximum action count and report whether the run ended because of a clean state or the action budget.

Suggested deterministic cases:
- Both rooms initially clean: zero cleaning actions.
- A clean and B dirty, starting in A: move right, then clean.
- Both dirty, starting in B: clean B, move left, clean A.
- Dirt introduced after each action: stop at the configured budget.

Record the initial state, action sequence, final state and termination reason. These are requirements for a future extension, not claims about the existing script.
