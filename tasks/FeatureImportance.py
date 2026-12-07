"""
FeatureImportance.py -- Step 6e: which features drive satisfaction?
Decision Tree + Random Forest on an 80/20 split.
Settings are tuned for speed so a full run fits inside the 2-minute schedule.
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

from common import OUTPUT_DIR, RANDOM_STATE, TARGET, get_logger, load_clean

logger = get_logger("FeatureImportance")
ORDER = ["Eco", "Eco Plus", "Business"]


def _plot(imp: pd.Series, title: str, fname: str):
    plt.figure(figsize=(8, 7))
    imp.sort_values().plot(kind="barh", color="teal")
    plt.title(title); plt.xlabel("Importance"); plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, fname), dpi=110); plt.close()
    logger.info("Saved %s", fname)


def run():
    df = load_clean()
    y = (df[TARGET] == "satisfied").astype(int)
    X = df.drop(columns=[TARGET]).copy()
    X["Class"] = X["Class"].map({c: i for i, c in enumerate(ORDER)})
    X = pd.get_dummies(X, columns=["Gender", "Customer Type", "Type of Travel"], drop_first=True)

    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, random_state=RANDOM_STATE, stratify=y)

    dt = DecisionTreeClassifier(max_depth=6, random_state=RANDOM_STATE).fit(X_tr, y_tr)
    dt_imp = pd.Series(dt.feature_importances_, index=X.columns).sort_values(ascending=False)
    logger.info("Decision Tree accuracy: %.3f", dt.score(X_te, y_te))
    logger.info("Decision Tree top 5 features:\n%s", dt_imp.head(5).round(3).to_string())

    rf = RandomForestClassifier(n_estimators=100, max_depth=8, n_jobs=-1, random_state=RANDOM_STATE).fit(X_tr, y_tr)
    rf_imp = pd.Series(rf.feature_importances_, index=X.columns).sort_values(ascending=False)
    logger.info("Random Forest accuracy: %.3f", rf.score(X_te, y_te))
    logger.info("Random Forest top 5 features:\n%s", rf_imp.head(5).round(3).to_string())

    _plot(dt_imp, "Decision Tree - Feature Importance", "dt_feature_importance.png")
    _plot(rf_imp, "Random Forest - Feature Importance", "rf_feature_importance.png")
    return {"decision_tree_top_feature": dt_imp.idxmax(), "random_forest_top_feature": rf_imp.idxmax()}


if __name__ == "__main__":
    run()
