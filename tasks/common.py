"""
common.py -- shared helpers for every task script.

Keeps data loading, cleaning and logging in ONE place so that all tasks see
exactly the same data. Every task imports from here.
"""
import logging
import os

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(HERE, "..", "data", "train.csv")
OUTPUT_DIR = os.path.join(HERE, "..", "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

TARGET = "satisfaction"
# Rows used by the pipeline. The raw file has ~104k rows; a fixed random sample
# keeps every scheduled run well inside the 2-minute interval.
# Set to None to use the full file.
SAMPLE_SIZE = 30000
RANDOM_STATE = 42

NUMERIC_COLS = ["Age", "Flight Distance", "Departure Delay in Minutes", "Arrival Delay in Minutes"]
CATEGORICAL_COLS = ["Gender", "Customer Type", "Type of Travel", "Class"]


def get_logger(name: str) -> logging.Logger:
    """Logger under the 'pipeline' namespace.

    The flow registers 'pipeline' with Prefect (PREFECT_LOGGING_EXTRA_LOGGERS),
    so everything logged here appears in the Prefect Cloud run logs.
    """
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
    # basicConfig is a no-op when Prefect has already configured logging, so set the level explicitly
    logging.getLogger("pipeline").setLevel(logging.INFO)
    return logging.getLogger(f"pipeline.{name}")


def load_raw(path: str = DATA_PATH) -> pd.DataFrame:
    """Load the raw CSV (drops only the unnamed index column and the id)."""
    df = pd.read_csv(path)
    df = df.drop(columns=[c for c in df.columns if c.startswith("Unnamed") or c == "id"])
    return df


def sample(df: pd.DataFrame) -> pd.DataFrame:
    if SAMPLE_SIZE and len(df) > SAMPLE_SIZE:
        return df.sample(SAMPLE_SIZE, random_state=RANDOM_STATE).reset_index(drop=True)
    return df


def impute_numeric(df: pd.DataFrame) -> pd.DataFrame:
    """Median-impute every numeric column that has missing values."""
    df = df.copy()
    for col in df.select_dtypes(include="number").columns:
        if df[col].isnull().any():
            df[col] = df[col].fillna(df[col].median())
    return df


def load_clean() -> pd.DataFrame:
    """Sampled + imputed dataframe -- what every downstream task works on."""
    return impute_numeric(sample(load_raw()))
