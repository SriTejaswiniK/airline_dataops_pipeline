"""
Normalization.py -- Step 3: Min-Max scale numeric columns to [0, 1].
Originals are kept; scaled copies get a '_normalized' suffix.
"""
from sklearn.preprocessing import MinMaxScaler

from common import NUMERIC_COLS, get_logger, load_clean

logger = get_logger("Normalization")


def run():
    df = load_clean()
    scaled = MinMaxScaler().fit_transform(df[NUMERIC_COLS])
    for i, col in enumerate(NUMERIC_COLS):
        df[f"{col}_normalized"] = scaled[:, i]
        logger.info("Normalized '%s': [%s, %s] -> [%.2f, %.2f]", col, df[col].min(), df[col].max(),
                    df[f"{col}_normalized"].min(), df[f"{col}_normalized"].max())
    return df


if __name__ == "__main__":
    run()
