"""
Encoding.py -- Step 4: encode categorical features.
 - Binary encoding : Gender, Customer Type, Type of Travel, target
 - Ordinal/label   : Class (Eco < Eco Plus < Business) -- natural order, not alphabetical
 - One-hot         : Class (shown for comparison with the ordinal version)
"""
import pandas as pd

from common import TARGET, get_logger, load_clean

logger = get_logger("Encoding")
CLASS_ORDER = ["Eco", "Eco Plus", "Business"]


def run():
    df = load_clean()
    for col in ["Gender", "Customer Type", "Type of Travel"]:
        cats = sorted(df[col].unique())
        mapping = {cats[0]: 0, cats[1]: 1}
        df[f"{col}_binary"] = df[col].map(mapping)
        logger.info("Binary encoded '%s' with mapping %s", col, mapping)

    target_map = {"neutral or dissatisfied": 0, "satisfied": 1}
    df[f"{TARGET}_binary"] = df[TARGET].map(target_map)
    logger.info("Binary encoded target '%s' with mapping %s", TARGET, target_map)

    order_map = {c: i for i, c in enumerate(CLASS_ORDER)}
    df["Class_ordinal"] = df["Class"].map(order_map)
    logger.info("Ordinal encoded 'Class' with order %s", CLASS_ORDER)

    onehot = pd.get_dummies(df["Class"], prefix="Class")
    df = pd.concat([df, onehot], axis=1)
    logger.info("One-hot encoded 'Class' -> %s", list(onehot.columns))
    logger.info("Encoded dataframe shape: %s", df.shape)
    return df


if __name__ == "__main__":
    run()
