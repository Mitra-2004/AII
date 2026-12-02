# Vacuum agent extension cases

Before adding configurable initial states, define these expected behaviors: both rooms clean means zero cleaning actions; only the current room dirty means one cleaning action; only the remote room dirty means a move followed by cleaning. A changing environment requires an explicit stopping policy or step limit. These cases describe a proposed extension, not functionality verified in the current script.
