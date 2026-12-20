# Artificial Intelligence lab

## Vacuum cleaner reflex agent

Run `python p1.py` with Python 3. No third-party dependencies are needed for this example.

The initial state has two dirty rooms, A and B, and the agent starts in A. The agent sucks dirt when its current room is dirty; otherwise it moves to the other room. The expected action sequence is SUCK in A, move right, SUCK in B. Both rooms then become clean and the script terminates.

The environment is deterministic and static. The action selection is reflex-based, but the termination check directly inspects both rooms, so it assumes global state access for stopping. Rationality here depends on a performance measure favoring clean rooms and avoiding unnecessary movement; this demonstration does not model energy, new dirt, or sensor noise.

## Regression testing

From the repository root, run `python -m unittest discover -s tests -v`. The vacuum-agent test launches the original script in a separate Python process, checks the expected action sequence and final clean state, and fails if the process exceeds five seconds. No additional packages are required. This test covers the default initial state, not every possible environment.

See the [step-by-step state trace](docs/reflex-agent-trace.md) for the default vacuum-agent run and its stopping assumption.

See [environment assumptions and performance limitations](docs/reflex-agent-limitations.md) before extending the agent to changing or noisy environments.

For further study, see [bounded simulation extensions](docs/reflex-agent-extension.md) and [static-environment termination reasoning](docs/reflex-agent-termination-proof.md).

See [PEAS and illustrative performance scoring](docs/reflex-agent-peas.md) for the vacuum agent.

See [environment classification](docs/agent-environment-classification.md) for observability, sequential decisions and static-environment assumptions.

## Reasoning about initial states

For a static two-room environment with accurate sensing, an agent starting in A needs at most three actions to clean both rooms: clean A if needed, move to B if it is dirty, and clean B if needed. This bound assumes global termination checks and counts cleaning and movement as one action each; it is not a bound for dynamic environments.

## Reusable simulation

Run `python vacuum_simulation.py` for a compact action trace. The `simulate(rooms, start)` function accepts both room states and either starting location, returns a copied final state and action list, and performs no work when both rooms are initially clean. The original `p1.py` demonstration is unchanged.

Run `python -m unittest discover -s tests -v` from the repository root to include coverage of all eight static initial state/location combinations and invalid inputs. The simulator still assumes global knowledge for termination; it does not model new dirt or sensor noise.
