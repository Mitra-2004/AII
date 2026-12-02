# Reflex agent environment assumptions

The default two-room trace assumes deterministic movement, reliable dirt detection and no new dirt. For a clean initial environment, an ideal stopping condition should avoid unnecessary actions. If dirt can reappear, a one-time all-clean check no longer guarantees future cleanliness. With noisy sensors, repeated observations or a belief state may be needed. These are conceptual extensions, not features claimed to exist in p1.py.

A useful comparison metric is action count: the documented default trace takes three actions, including two cleaning actions and one movement. A weighted score could penalize movement separately from cleaning. The current implementation does not calculate such a score.
