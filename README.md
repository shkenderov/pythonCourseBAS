# Temperature converter

A small Python script that converts a temperature between **Celsius** and **Fahrenheit**.

## Requirements

- Python 3 (no extra libraries - `argparse`, `math` and `sys` come with Python)

## How to use

There are two ways to run it, and you can mix them.

### 1. With command line options

```
python converter.py --mode c2f --degrees 37
37 °C = 98.60 °F

python converter.py --mode f2c --degrees 212
212 °F = 100.00 °C
```

| Option      | What it means              | Allowed values                                                           |
|-------------|----------------------------|--------------------------------------------------------------------------|
| `--mode`    | which way to convert       | `c2f` or `1` (Celsius → Fahrenheit), `f2c` or `2` (Fahrenheit → Celsius) |
| `--degrees` | the temperature to convert | any number, e.g. `37`, `-5.5` or `37,5`                                  |

### 2. Interactively

Run the script with no options and it asks you for whatever is missing:

```
python converter.py
Mode - 1) Celsius to Fahrenheit, 2) Fahrenheit to Celsius: 1
Degrees to convert: 37
37 °C = 98.60 °F
```

## Input checks

The script never crashes with a traceback. It refuses:

- a mode that is not `c2f` / `f2c` / `1` / `2`
- degrees that are not a number (`abc`, empty input, `nan`, `inf`)
- temperatures below absolute zero (-273.15 °C / -459.67 °F)

What happens next depends on how the value was given:

- **on the command line** - an error message is printed and the script exits with code `1`

  ```
  python converter.py --mode c2f --degrees abc
  Error: 'abc' is not a number
  ```

- **interactively** - the script explains the mistake and asks again

  ```
  Degrees to convert: hot
  Error: 'hot' is not a number. Please try again.
  Degrees to convert:
  ```

Pressing `Ctrl+C` while the script waits for input exits cleanly as well.

To see all options:

```
python converter.py --help
```
