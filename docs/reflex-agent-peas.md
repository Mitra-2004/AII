# PEAS for the vacuum agent

Performance: clean both rooms while limiting unnecessary movement. Environment: rooms A and B, each clean or dirty. Actuators: move left, move right and suck. Sensors: current location and dirt status, with global room state additionally available to the stopping condition in the example. A real robot would require a richer sensor and actuator model.

## Measuring performance

For the default two-dirty-room run, the expected counts are two cleaning actions and one movement. A simple score for a static environment is clean rooms minus 0.1 times movements; the default run scores 1.9. This is an illustrative external metric, not a reward implemented in the script.
