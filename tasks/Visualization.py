"""
Visualization.py -- Step 6d: univariate + bivariate charts saved to output/.
Scatter plots use a 5,000-row sample so rendering stays fast.
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

from common import OUTPUT_DIR, RANDOM_STATE, TARGET, get_logger, load_clean

logger = get_logger("Visualization")


def _save(name: str):
    plt.tight_layout()
    path = os.path.join(OUTPUT_DIR, name)
    plt.savefig(path, dpi=110)
    plt.close("all")
    logger.info("Saved %s", path)
    return path


def run():
    df = load_clean()
    small = df.sample(min(5000, len(df)), random_state=RANDOM_STATE)

    # ---- Univariate ----
    plt.figure(figsize=(7, 5)); sns.histplot(df["Age"], bins=30, kde=True, color="steelblue")
    plt.title("Univariate: Age distribution"); _save("uni_age_hist.png")

    plt.figure(figsize=(7, 5)); sns.countplot(data=df, x="Class", order=["Eco", "Eco Plus", "Business"])
    plt.title("Univariate: Passengers by travel class"); _save("uni_class_count.png")

    plt.figure(figsize=(7, 5)); sns.countplot(data=df, x=TARGET)
    plt.title("Univariate: Satisfaction (target balance)"); _save("uni_target_count.png")

    # ---- Bivariate ----
    plt.figure(figsize=(7, 5)); sns.countplot(data=df, x="Class", hue=TARGET, order=["Eco", "Eco Plus", "Business"])
    plt.title("Bivariate: Satisfaction by class"); _save("bi_class_vs_satisfaction.png")

    plt.figure(figsize=(7, 5)); sns.boxplot(data=df, x=TARGET, y="Age")
    plt.title("Bivariate: Age by satisfaction"); _save("bi_age_box.png")

    plt.figure(figsize=(7, 5))
    sns.scatterplot(data=small, x="Departure Delay in Minutes", y="Arrival Delay in Minutes", hue=TARGET, alpha=0.5)
    plt.title("Bivariate: Departure vs arrival delay (5k sample)"); _save("bi_delay_scatter.png")

    grid = sns.FacetGrid(df, row="Type of Travel", col="Customer Type", hue=TARGET, margin_titles=True, height=2.6)
    grid.map(sns.histplot, "Age", bins=15, alpha=0.6); grid.add_legend()
    grid.savefig(os.path.join(OUTPUT_DIR, "bi_facetgrid.png")); plt.close("all")
    logger.info("Saved facet grid")

    return {"output_dir": OUTPUT_DIR, "plots": 7}


if __name__ == "__main__":
    run()
