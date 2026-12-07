"""
CorrelationCoefficient.py -- Step 6b: correlation matrix + heatmap.
Covers numeric columns, the 1-5 service ratings and the binary target.
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

from common import OUTPUT_DIR, TARGET, get_logger, load_clean

logger = get_logger("CorrelationCoefficient")


def run():
    df = load_clean()
    df["satisfied_flag"] = (df[TARGET] == "satisfied").astype(int)
    corr = df.select_dtypes(include="number").corr()

    top = corr["satisfied_flag"].drop("satisfied_flag").sort_values(key=abs, ascending=False).head(5)
    logger.info("Top 5 numeric correlations with satisfaction:\n%s", top.round(3).to_string())

    plt.figure(figsize=(13, 10))
    sns.heatmap(corr, cmap="coolwarm", center=0, annot=True, fmt=".1f", annot_kws={"size": 6})
    plt.title("Correlation Heatmap - Airline Passenger Satisfaction")
    plt.tight_layout()
    path = os.path.join(OUTPUT_DIR, "correlation_heatmap.png")
    plt.savefig(path, dpi=110)
    plt.close()
    logger.info("Saved %s", path)
    return {"top_feature": top.index[0], "top_r": float(top.iloc[0])}


if __name__ == "__main__":
    run()
