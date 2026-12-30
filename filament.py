"""Estimate material cost from a slicer's weight in grams."""
from math import isfinite


def cost(grams, price_per_spool, spool_grams=1000):
    """Return material cost in the same currency as the spool price."""
    if not all(map(isfinite, (grams, price_per_spool, spool_grams))):
        raise ValueError("Inputs must be finite")
    if grams < 0 or price_per_spool < 0 or spool_grams <= 0:
        raise ValueError("Use nonnegative weight and price, and positive spool size")
    return grams / spool_grams * price_per_spool


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("grams", type=float)
    parser.add_argument("price", type=float, help="Price of one spool")
    parser.add_argument("--spool-grams", type=float, default=1000)
    parser.add_argument("--copies", type=int, default=1, help="Number of identical prints")
    parser.add_argument("--waste", type=float, default=0, help="Extra material as a percentage")
    parser.add_argument("--remaining", type=float, help="Available filament in grams")
    args = parser.parse_args()
    if args.copies < 1:
        parser.error("Specify at least one copy")
    if not isfinite(args.waste) or args.waste < 0:
        parser.error("Waste must be a finite nonnegative percentage")
    required = args.grams * args.copies * (1 + args.waste / 100)
    if args.remaining is not None:
        if not isfinite(args.remaining) or args.remaining < 0:
            parser.error("Remaining weight must be finite and nonnegative")
        if required > args.remaining:
            parser.error(f"Short by {required - args.remaining:.2f} g")
    try:
        print(f"{cost(required, args.price, args.spool_grams):.2f}")
    except ValueError as error:
        parser.error(str(error))
