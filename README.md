# Temperature converter

A small Python script that converts a temperature between **Celsius** and **Fahrenheit**.

## Requirements

- Python 3

No extra libraries are needed: `argparse`, `math` and `sys` come with Python.

## How to use

Run the script from the command line and give it two options:

| Option | What it means | Allowed values |
|---|---|---|
| `--mode` | which way to convert | `c2f` (Celsius → Fahrenheit) or `f2c` (Fahrenheit → Celsius) |
| `--degrees` | the temperature to convert | any number, e.g. `37` or `-5.5` |

## Examples

```
python converter.py --mode c2f --degrees 37
37.0 °C = 98.60 °F

python converter.py --mode f2c --degrees 212
212.0 °F = 100.00 °C
```

## Input checks

The script stops with a clear message instead of crashing when:

- `--degrees` is not a number (e.g. `abc`)
- `--mode` is not `c2f` or `f2c`
- the temperature is below absolute zero (-273.15 °C / -459.67 °F)
- an option is missing

Example:

```
python converter.py --mode c2f --degrees abc
Error: could not convert string to float: 'abc'
```

To see all options, run:

```
python converter.py --help
```