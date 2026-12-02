# Changing environments

The default vacuum example assumes dirt does not reappear. If room A becomes dirty again after the agent moves to B, the original three-action trace no longer guarantees a clean final state. A dynamic environment requires repeated observations and a stopping policy, such as a fixed action budget. This is a conceptual extension, not an implemented feature.
