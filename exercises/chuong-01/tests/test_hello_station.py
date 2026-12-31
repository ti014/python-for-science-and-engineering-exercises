from pathlib import Path
import subprocess
import sys

SCRIPT = Path(__file__).parents[1] / "starter" / "hello_station.py"


def test_startup_card_runs_and_names_station():
    result = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True, check=True)
    assert "TRẠM" in result.stdout.upper()
    assert "PYTHON" in result.stdout.upper()
