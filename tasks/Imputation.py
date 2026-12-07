"""
Imputation.py -- Step 2: handle missing values in numeric columns.
'Arrival Delay in Minutes' has missing values; delays are right-skewed, so the
MEDIAN is used instead of the mean (less affected by extreme delays).
"""
from common import get_logger, impute_numeric, load_raw, sample

logger = get_logger("Imputation")


def run():
    df = sample(load_raw())
    before = df.isnull().sum()
    before = before[before > 0]
    logger.info("Missing numeric values BEFORE imputation:\n%s", before.to_string() if len(before) else "none")

    medians = {c: float(df[c].median()) for c in before.index}
    cleaned = impute_numeric(df)
    for col, med in medians.items():
        logger.info("Imputed '%s' with median = %.2f", col, med)

    after = int(cleaned.isnull().sum().sum())
    logger.info("Missing values AFTER imputation: %d", after)
    return {"imputed_columns": list(medians), "missing_after": after}


if __name__ == "__main__":
    run()
