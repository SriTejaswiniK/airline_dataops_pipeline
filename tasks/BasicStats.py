"""
BasicStats.py -- Step 1: data ingestion check (raw data).
Shape, dtypes, missing values, summary statistics and target balance.
"""
from common import TARGET, get_logger, load_raw

logger = get_logger("BasicStats")


def run():
    df = load_raw()
    logger.info("Ingested raw dataset: %d rows x %d columns", *df.shape)
    logger.info("Column dtypes:\n%s", df.dtypes.to_string())

    missing = df.isnull().sum()
    logger.info("Missing values per column (non-zero only):\n%s",
                missing[missing > 0].to_string() if missing.sum() else "none")
    logger.info("Summary statistics (numeric):\n%s", df.describe().T.to_string())
    logger.info("Summary statistics (categorical):\n%s", df.describe(include="object").T.to_string())

    balance = df[TARGET].value_counts(normalize=True).round(3)
    logger.info("Target '%s' balance:\n%s", TARGET, balance.to_string())

    return {"rows": int(df.shape[0]), "cols": int(df.shape[1]), "missing_total": int(missing.sum())}


if __name__ == "__main__":
    run()
