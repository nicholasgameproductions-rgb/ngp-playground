# NGP Playground

## Filament cost calculator

Use Python 3.8+ from this folder. On Windows you can substitute `py` for `python`.

```sh
python filament.py 125 20
python filament.py 125 20 --copies 3 --waste 20
```

The first command prices 125 g from a $20 kilogram spool at $2.50.
The second prices three prints with 20% extra material. That's 450 g total, or $9.00.

Use `--spool-grams 500` for a half-kilo spool. Enter the price of the whole spool.
Skip the waste allowance if your slicer already includes it. Estimates exclude electricity and labor.

Run the test suite with `python -m unittest`.
