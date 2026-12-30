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
    args = parser.parse_args()
    if args.copies < 1:
        parser.error("Specify at least one copy")
    if not isfinite(args.waste) or args.waste < 0:
        parser.error("Waste must be a finite nonnegative percentage")
    try:
        print(f"{cost(args.grams * args.copies * (1 + args.waste / 100), args.price, args.spool_grams):.2f}")
    except ValueError as error:
        parser.error(str(error))
