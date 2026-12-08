import argparse

from mitp_lab8.converter import Unit, convert_length


def main() -> None:
    parser = argparse.ArgumentParser(description="Конвертер единиц длины.")
    parser.add_argument("value", type=float, help="исходное числовое значение")
    parser.add_argument("source", type=Unit, choices=tuple(Unit), help="исходная единица")
    parser.add_argument("target", type=Unit, choices=tuple(Unit), help="единица результата")
    args = parser.parse_args()

    try:
        result = convert_length(args.value, args.source, args.target)
    except ValueError as error:
        parser.error(str(error))
    print(f"{result:.15g} {args.target}")
