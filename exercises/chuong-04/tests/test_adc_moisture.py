import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "starter"))
from adc_moisture import evaluate_adc


def test_adc_edges_and_threshold():
    moisture, valid, irrigation = evaluate_adc(0)
    assert (moisture, valid, irrigation) == (0.0, True, True)
    moisture, valid, irrigation = evaluate_adc(410)
    assert valid is True and irrigation is False
    _, valid, irrigation = evaluate_adc(-1)
    assert valid is False and irrigation is False
    _, valid, irrigation = evaluate_adc(1024)
    assert valid is False and irrigation is False
