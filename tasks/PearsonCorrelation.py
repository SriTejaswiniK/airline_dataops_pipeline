"""
PearsonCorrelation.py -- Step 6c: numeric vs numeric correlation with p-value.
"""
from scipy import stats

from common import get_logger, load_clean

logger = get_logger("PearsonCorrelation")
PAIRS = [
    ("Departure Delay in Minutes", "Arrival Delay in Minutes"),
    ("Age", "Flight Distance"),
]


def _interpret(r: float) -> str:
    m = abs(r)
    strength = ("negligible" if m < 0.1 else "weak" if m < 0.3 else "weak-to-moderate" if m < 0.5
                else "moderate" if m < 0.7 else "strong")
    return f"{strength} {'positive' if r >= 0 else 'negative'}"


def run():
    df = load_clean()
    results = {}
    for a, b in PAIRS:
        r, p = stats.pearsonr(df[a], df[b])
        logger.info("Pearson r(%s, %s) = %.4f (p=%.3g) -> %s", a, b, r, p, _interpret(r))
        results[f"{a} vs {b}"] = {"r": float(r), "p_value": float(p), "interpretation": _interpret(r)}
    return results


if __name__ == "__main__":
    run()
