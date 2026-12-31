"""Keep a pump stable around two moisture thresholds."""


def next_pump_state(moisture_pct: float, previous_state: bool) -> bool:
    """Return the next pump state for one valid moisture reading."""
    # TODO: validate 0..100 or raise ValueError.
    # TODO: use 35% and 65% as the two thresholds.
    raise NotImplementedError
