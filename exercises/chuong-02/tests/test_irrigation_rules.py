import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "starter"))
from irrigation_rules import pump_command


def test_boundaries_and_invalid_values():
    assert pump_command(-1) == "ERROR"
    assert pump_command(0) == "ON"
    assert pump_command(39.9) == "ON"
    assert pump_command(40) == "OFF"
    assert pump_command(100) == "OFF"
    assert pump_command(100.1) == "ERROR"
