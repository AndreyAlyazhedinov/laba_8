from enum import StrEnum
from math import isfinite


class Unit(StrEnum):
    MILLIMETER = "mm"
    CENTIMETER = "cm"
    METER = "m"
    KILOMETER = "km"


METERS_PER_UNIT = {
    Unit.MILLIMETER: 0.001,
    Unit.CENTIMETER: 0.01,
    Unit.METER: 1.0,
    Unit.KILOMETER: 1000.0,
}


def convert_length(value: float, source: Unit, target: Unit) -> float:
    """Переводит неотрицательную длину из одной единицы в другую."""
    if not isfinite(value) or value < 0:
        raise ValueError("Длина должна быть конечным неотрицательным числом.")

    factor = METERS_PER_UNIT[source] / METERS_PER_UNIT[target]
    result = value * factor
    if not isfinite(result):
        raise ValueError("Результат слишком велик.")
    return result
