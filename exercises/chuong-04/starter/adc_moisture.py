"""Convert a 10-bit ADC reading to the irrigation decision."""


def evaluate_adc(raw_adc: int) -> tuple[float, bool, bool]:
    """Return moisture percentage, validity, and irrigation flag."""
    # TODO: convert raw_adc using the 0..1023 scale.
    # TODO: reject readings outside 0..1023.
    # TODO: request irrigation below 40% only for valid readings.
    raise NotImplementedError
