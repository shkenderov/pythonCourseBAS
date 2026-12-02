import argparse
import math
import sys


def celsius_to_fahrenheit(c):
    return c * 9 / 5 + 32


def fahrenheit_to_celsius(f):
    return (f - 32) * 5 / 9


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Convert a temperature between Celsius and Fahrenheit."
    )
    parser.add_argument(
        "--mode",
        required=True,
        help="c2f = Celsius to Fahrenheit, f2c = Fahrenheit to Celsius",
    )
    parser.add_argument(
        "--degrees",
        required=True,
        help="the temperature to convert, e.g. 37",
    )
    args = parser.parse_args()

    try:
        # float() raises ValueError if the text is not a number
        degrees = float(args.degrees)

        # "nan" and "inf" are accepted by float(), but they are not temperatures
        if not math.isfinite(degrees):
            raise ValueError(f"'{args.degrees}' is not a real temperature")

        if args.mode == "c2f":
            if degrees < -273.15:
                raise ValueError("a temperature cannot be below -273.15 °C (absolute zero)")
            result = celsius_to_fahrenheit(degrees)
            print(f"{degrees} °C = {result:.2f} °F")
        elif args.mode == "f2c":
            if degrees < -459.67:
                raise ValueError("a temperature cannot be below -459.67 °F (absolute zero)")
            result = fahrenheit_to_celsius(degrees)
            print(f"{degrees} °F = {result:.2f} °C")
        else:
            raise ValueError(f"unknown mode '{args.mode}', use c2f or f2c")

    except ValueError as error:
        print(f"Error: {error}")
        sys.exit(1)