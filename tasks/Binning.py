"""
Binning.py -- Step 5: discretise numeric columns two ways.
 - Distance (equal-width) bins : each bin spans the same value range
 - Frequency (equal-depth) bins: each bin holds ~the same number of rows
"""
import pandas as pd

from common import get_logger, load_clean

logger = get_logger("Binning")
N_BINS = 5


def run():
    df = load_clean()
    for col in ["Age", "Flight Distance"]:
        dist = pd.cut(df[col], bins=N_BINS)
        freq = pd.qcut(df[col], q=N_BINS, duplicates="drop")
        logger.info("Equal-width bins for '%s':\n%s", col, dist.value_counts().sort_index().to_string())
        logger.info("Equal-frequency bins for '%s':\n%s", col, freq.value_counts().sort_index().to_string())
        df[f"{col}_bins_dist"] = dist
        df[f"{col}_bins_freq"] = freq
    return df


if __name__ == "__main__":
    run()
