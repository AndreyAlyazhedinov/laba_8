import pytest

from mitp_lab8.converter import Unit, convert_length


@pytest.mark.parametrize(
    ("value", "source", "target", "expected"),
    [
        (1.5, Unit.KILOMETER, Unit.METER, 1500),
        (125, Unit.CENTIMETER, Unit.METER, 1.25),
        (1, Unit.MILLIMETER, Unit.KILOMETER, 0.000001),
        (0, Unit.METER, Unit.CENTIMETER, 0),
        (2.5, Unit.METER, Unit.METER, 2.5),
    ],
)
def test_convert_length(value, source, target, expected):
    assert convert_length(value, source, target) == pytest.approx(expected)


@pytest.mark.parametrize("value", [-1, float("inf"), float("nan")])
def test_rejects_invalid_length(value):
    with pytest.raises(ValueError, match="неотрицательным"):
        convert_length(value, Unit.METER, Unit.CENTIMETER)


def test_rejects_overflow():
    with pytest.raises(ValueError, match="слишком велик"):
        convert_length(1e308, Unit.KILOMETER, Unit.MILLIMETER)
