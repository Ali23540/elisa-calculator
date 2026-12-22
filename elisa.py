"""Estimate sample concentrations from an ELISA standard curve.

Usage: python elisa.py example_data.csv
"""
import csv
import math
import sys
from collections import defaultdict


def read_plate(path):
    standards, samples = defaultdict(list), defaultdict(list)
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            od = float(row["od"])
            if row["type"] == "standard":
                standards[float(row["concentration"])].append(od)
            elif row["type"] == "blank":
                standards[0.0].append(od)
            else:
                samples[row["name"]].append(od)
    return standards, samples


def mean(values):
    return sum(values) / len(values)


def estimate(od, curve):
    """Interpolate between the two nearest standards (log concentration).

    curve is a list of (od, concentration) sorted by od.
    Returns None if od is outside the standard range.
    """
    for (od1, c1), (od2, c2) in zip(curve, curve[1:]):
        if od1 <= od <= od2:
            fraction = (od - od1) / (od2 - od1)
            return 10 ** (math.log10(c1) + fraction * (math.log10(c2) - math.log10(c1)))
    return None


def main(path):
    standards, samples = read_plate(path)
    blank = mean(standards.pop(0.0)) if 0.0 in standards else 0.0
    curve = sorted((mean(ods) - blank, conc) for conc, ods in standards.items())
    print(f"{'Sample':<12}{'Mean OD':>9}{'Conc (pg/mL)':>15}")
    for name, ods in samples.items():
        od = mean(ods) - blank
        conc = estimate(od, curve)
        result = "out of range" if conc is None else f"{conc:.1f}"
        print(f"{name:<12}{od:>9.3f}{result:>15}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
