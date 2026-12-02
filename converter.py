import argparse
import math
import sys

ABSOLUTE_ZERO_C = -273.15
ABSOLUTE_ZERO_F = -459.67

# What the user may type for each mode (the menu numbers work too).
MODES = {"1": "c2f", "c2f": "c2f", "2": "f2c", "f2c": "f2c"}


def celsius_to_fahrenheit(c):
    return c * 9 / 5 + 32


def fahrenheit_to_celsius(f):
    return (f - 32) * 5 / 9


def parse_mode(text):
    """Turn what the user typed into "c2f" or "f2c", or raise ValueError."""
    mode = MODES.get(text.strip().lower())
    if mode is None:
        raise ValueError(f"unknown mode '{text}' - use c2f (or 1) / f2c (or 2)")
    return mode


def parse_degrees(text, mode):
    """Turn what the user typed into a valid temperature, or raise ValueError."""
    # People often type a decimal comma (37,5), so we accept it as well.
    cleaned = text.strip().replace(",", ".")
    try:
        degrees = float(cleaned)
    except ValueError:
        raise ValueError(f"'{text}' is not a number")

    # float() happily accepts "nan" and "inf", but they are not temperatures.
    if not math.isfinite(degrees):
        raise ValueError(f"'{text}' is not a real temperature")

    if mode == "c2f" and degrees < ABSOLUTE_ZERO_C:
        raise ValueError(f"nothing is colder than {ABSOLUTE_ZERO_C} °C (absolute zero)")
    if mode == "f2c" and degrees < ABSOLUTE_ZERO_F:
        raise ValueError(f"nothing is colder than {ABSOLUTE_ZERO_F} °F (absolute zero)")
    return degrees


def convert(mode, degrees):
    """Do the conversion and return the line to show to the user."""
    if mode == "c2f":
        return f"{degrees:g} °C = {celsius_to_fahrenheit(degrees):.2f} °F"
    return f"{degrees:g} °F = {fahrenheit_to_celsius(degrees):.2f} °C"


def ask(question, parse):
    """Keep asking until the answer is valid."""
    while True:
        try:
            return parse(input(question))
        except ValueError as error:
            print(f"Error: {error}. Please try again.")


def main():
    parser = argparse.ArgumentParser(
        description="Convert a temperature between Celsius and Fahrenheit. "
        "Run without options to be asked for the values."
    )
    parser.add_argument("--mode", help="c2f = Celsius to Fahrenheit, f2c = Fahrenheit to Celsius")
    parser.add_argument("--degrees", help="the temperature to convert, e.g. 37 or -5.5")
    args = parser.parse_args()

    try:
        # Anything given on the command line is used as is (one mistake = exit);
        # anything missing is asked for with input() (one mistake = ask again).
        if args.mode is not None:
            mode = parse_mode(args.mode)
        else:
            mode = ask("Mode - 1) Celsius to Fahrenheit, 2) Fahrenheit to Celsius: ", parse_mode)

        if args.degrees is not None:
            degrees = parse_degrees(args.degrees, mode)
        else:
            degrees = ask("Degrees to convert: ", lambda text: parse_degrees(text, mode))

        print(convert(mode, degrees))
    except ValueError as error:
        print(f"Error: {error}")
        sys.exit(1)
    except (KeyboardInterrupt, EOFError):
        # Ctrl+C / Ctrl+D while we are waiting for input - leave quietly.
        print("\nBye!")
        sys.exit(1)


if __name__ == "__main__":
    main()
