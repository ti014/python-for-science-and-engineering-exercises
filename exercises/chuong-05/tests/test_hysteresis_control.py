import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parents[1] / "starter"))
from hysteresis_control import next_pump_state


def test_hysteresis_keeps_previous_state_between_thresholds():
    assert next_pump_state(34.9, False) is True
    assert next_pump_state(35, True) is True
    assert next_pump_state(48.5, False) is False
    assert next_pump_state(48.5, True) is True
    assert next_pump_state(65, True) is False


def test_invalid_reading_raises():
    with pytest.raises(ValueError):
        next_pump_state(-0.1, False)
