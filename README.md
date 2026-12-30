# NGP Playground

**[Download Spool Check](https://github.com/nicholasgameproductions-rgb/ngp-playground/raw/refs/heads/main/spool.html)** and open the saved HTML file in your browser. No Python, installation or internet connection required after download. Enter the remaining filament weight to see if you can finish a batch.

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


## Public PR tracker

Run `python tracker.py nicholasgameproductions-rgb` or substitute any GitHub username.
The script sends the username to GitHub's public REST search API and counts merged pull requests.
No token is needed. Private work, indexing delays and GitHub's award rules may affect the estimate.
The profile itself is authoritative. [Community tier reference](https://github.com/Schweinepriester/github-profile-achievements).
