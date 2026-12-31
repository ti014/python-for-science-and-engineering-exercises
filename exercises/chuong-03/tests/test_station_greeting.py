from pathlib import Path
import subprocess
import sys

SCRIPT = Path(__file__).parents[1] / "starter" / "station_greeting.py"


def test_greeting_has_three_lines_and_threshold():
    result = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True, check=True)
    lines = [line for line in result.stdout.splitlines() if line.strip()]
    assert len(lines) == 3
    assert any("40%" in line for line in lines)
