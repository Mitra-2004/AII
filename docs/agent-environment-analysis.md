# PEAS analysis

For the two-room vacuum example, performance can reward clean rooms and penalize actions; environment consists of rooms A and B; actuators are suck and move; sensors indicate location and local dirt. A global termination check assumes more information than those local sensors provide. In a partially observable version, maintain a record of visited rooms and observed dirt, and state the assumption that dirt does not reappear. Compare this with a dynamic environment where a previously clean room can become dirty.
