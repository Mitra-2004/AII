# Noisy sensor exercise

The current deterministic demonstration assumes correct dirt sensing. Consider a hypothetical false-clean observation in room A: a reflex agent could move without cleaning. Conversely a false-dirty observation can waste a suck action. To extend the exercise, simulate a seeded sequence of observations separately from actual dirt state, impose a maximum action count, and report actual remaining dirt and action count independently. Do not treat the current global stopping condition as a realistic local sensor.

## Suggested comparison

Use the same initial dirt state and random seed for each policy. Compare a single observation per action with a majority of three independent observations. Under independent error probability p, majority-vote error is 3p²(1-p)+p³; correlated errors invalidate this calculation. Count sensor reads separately from movement and cleaning actions.
