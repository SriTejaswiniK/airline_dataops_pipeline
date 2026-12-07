"""
ChiSquare.py -- Step 6a: categorical vs categorical association.
Chi-square test of independence between each categorical feature and the target.
(With ~30k rows almost everything is 'significant', so Cramer's V is also
reported as an effect size -- it shows HOW strong the association is.)
"""
import numpy as np
import pandas as pd
from scipy import stats

from common import CATEGORICAL_COLS, TARGET, get_logger, load_clean

logger = get_logger("ChiSquare")
ALPHA = 0.05


def run():
    df = load_clean()
    results = {}
    for col in CATEGORICAL_COLS:
        table = pd.crosstab(df[col], df[TARGET])
        chi2, p, dof, _ = stats.chi2_contingency(table)
        n = table.values.sum()
        cramers_v = float(np.sqrt(chi2 / (n * (min(table.shape) - 1))))
        verdict = "ASSOCIATED (reject H0)" if p < ALPHA else "independent (fail to reject H0)"
        logger.info("%s vs %s: chi2=%.2f dof=%d p=%.4g Cramer's V=%.3f -> %s",
                    col, TARGET, chi2, dof, p, cramers_v, verdict)
        results[col] = {"chi2": float(chi2), "p_value": float(p), "cramers_v": cramers_v}
    return results


if __name__ == "__main__":
    run()
