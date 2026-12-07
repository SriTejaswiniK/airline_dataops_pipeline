"""
workflow_airline.py -- Main Prefect flow (DataOps pipeline).

Runs the 10 task scripts in order and is scheduled to run every 2 minutes.
Every log line from the tasks shows up in the Prefect Cloud run logs.

Run once, locally:
    python -c "from workflow_airline import main_flow; main_flow()"

Serve on a 2-minute schedule (keep this terminal running):
    python workflow_airline.py
"""
import os
import sys

# Forward the tasks' 'pipeline.*' loggers to Prefect (must be set BEFORE importing prefect)
os.environ.setdefault("PREFECT_LOGGING_EXTRA_LOGGERS", "pipeline")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tasks"))

from prefect import flow, get_run_logger, task  # noqa: E402

import BasicStats, Imputation, Normalization, Encoding, Binning  # noqa: E402,E401
import ChiSquare, CorrelationCoefficient, PearsonCorrelation  # noqa: E402,E401
import Visualization, FeatureImportance  # noqa: E402,E401

FLOW_NAME = "airline-satisfaction-dataops"
DEPLOYMENT_NAME = "every-2-minutes"


def _make(name, module, retries=0):
    @task(name=name, retries=retries, retry_delay_seconds=5)
    def _t():
        logger = get_run_logger()
        logger.info("Starting task: %s", name)
        result = module.run()
        logger.info("Finished task: %s", name)
        return None if hasattr(result, "shape") else result  # don't persist big DataFrames
    return _t


basic_stats = _make("basic-stats", BasicStats, retries=1)
imputation = _make("imputation", Imputation)
normalization = _make("normalization", Normalization)
encoding = _make("encoding", Encoding)
binning = _make("binning", Binning)
chi_square = _make("chi-square", ChiSquare)
correlation = _make("correlation-matrix", CorrelationCoefficient)
pearson = _make("pearson-correlation", PearsonCorrelation)
visualization = _make("visualization", Visualization)
feature_importance = _make("feature-importance", FeatureImportance)


@flow(name=FLOW_NAME, log_prints=True)
def main_flow():
    logger = get_run_logger()
    logger.info("Pipeline started")
    # Tasks called in sequence inside a flow run in order -- no manual wiring needed.
    basic_stats()          # ingestion + summary stats + dtypes + missing values
    imputation()           # impute numeric NaNs
    normalization()        # min-max scaling
    encoding()             # binary / ordinal / one-hot
    binning()              # equal-width + equal-frequency
    chi_square()           # categorical vs categorical
    correlation()          # correlation matrix + heatmap
    pearson()              # numeric vs numeric
    visualization()        # univariate + bivariate plots
    feature_importance()   # decision tree + random forest
    logger.info("Pipeline complete")


if __name__ == "__main__":
    # interval=120 seconds -> every 2 minutes. limit=1 -> never run two at once.
    main_flow.serve(name=DEPLOYMENT_NAME, interval=120, limit=1, tags=["airline", "dataops"])
