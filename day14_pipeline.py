
from pathlib import Path
import sys
import subprocess
import time
import pandas as pd

from prefect import flow, task
from prefect.logging import get_run_logger


# PROJECT PATHS
PROJECT_DIR = Path(__file__).resolve().parent
DAY11_DIR = Path(r"D:\customer_orders_quality")

DATA_DIR = DAY11_DIR / "data"
OUTPUT_DIR = DAY11_DIR / "output"

DBT_DIR = PROJECT_DIR / "dbt_project"
EXPORT_DIR = PROJECT_DIR / "exports"

CUSTOMERS_FILE = DATA_DIR / "customer_data.csv"
SALES_FILE = DATA_DIR / "sales_data.csv"


# TASK 1: INGESTION
@task(
    retries=2,
    retry_delay_seconds=5,
    timeout_seconds=120
)
def ingest_task(force_failure=False):

    logger = get_run_logger()
    logger.info("INGESTION TASK STARTED")

    if force_failure:
        raise ValueError("Simulated ingestion failure")

    if not CUSTOMERS_FILE.exists():
        raise FileNotFoundError(CUSTOMERS_FILE)

    if not SALES_FILE.exists():
        raise FileNotFoundError(SALES_FILE)

    customers = pd.read_csv(CUSTOMERS_FILE)
    sales = pd.read_csv(SALES_FILE)

    metrics = {
        "customers_in": len(customers),
        "sales_in": len(sales),
        "rows_in": len(customers) + len(sales)
    }

    logger.info("Customer rows: %d", metrics["customers_in"])
    logger.info("Sales rows: %d", metrics["sales_in"])
    logger.info("Total ingested: %d", metrics["rows_in"])

    return metrics


# TASK 2: CLEANING AND VALIDATION
@task(
    retries=2,
    retry_delay_seconds=5,
    timeout_seconds=180
)
def validate_task():

    logger = get_run_logger()
    logger.info("VALIDATION TASK STARTED")

    # Reuse the completed Day 11 project
    sys.path.insert(0, str(DAY11_DIR))

    from quality_report import run_pipeline

    totals = run_pipeline(
        CUSTOMERS_FILE,
        SALES_FILE,
        OUTPUT_DIR
    )

    logger.info("VALIDATION COMPLETED")
    logger.info("Accepted rows: %d", totals["rows_out"])
    logger.info("Rejected rows: %d", totals["rows_rejected"])

    return totals


# TASK 3: DBT BUILD
@task(
    retries=2,
    retry_delay_seconds=5,
    timeout_seconds=300
)
def dbt_build_task():

    logger = get_run_logger()
    logger.info("DBT BUILD STARTED")

    dbt_executable = Path(sys.executable).with_name("dbt.exe")

    if not dbt_executable.exists():
        raise FileNotFoundError("dbt.exe not found in Prefect environment")

    result = subprocess.run(
        [
            str(dbt_executable),
            "build",
            "--project-dir", str(DBT_DIR),
            "--profiles-dir", str(DBT_DIR)
        ],
        cwd=str(PROJECT_DIR),
        capture_output=True,
        text=True,
        timeout=240
    )

    logger.info(result.stdout)

    if result.returncode != 0:
        logger.error(result.stderr)
        raise RuntimeError("dbt build failed")

    logger.info("DBT BUILD COMPLETED SUCCESSFULLY")

    return "SUCCESS"


# TASK 4: EXPORT SUMMARY
@task(
    retries=2,
    retry_delay_seconds=5,
    timeout_seconds=120
)
def export_task(ingestion, validation, dbt_status, duration):

    logger = get_run_logger()
    logger.info("EXPORT TASK STARTED")

    EXPORT_DIR.mkdir(parents=True, exist_ok=True)

    summary = {
        **ingestion,
        **validation,
        "dbt_status": dbt_status,
        "duration_seconds": round(duration, 2)
    }

    output_file = EXPORT_DIR / "pipeline_summary.csv"

    pd.DataFrame([summary]).to_csv(
        output_file,
        index=False
    )

    logger.info("SUMMARY EXPORTED: %s", output_file)
    logger.info("Pipeline duration: %.2f seconds", duration)
    logger.info("Rows processed: %d", ingestion["rows_in"])

    return str(output_file)


# MAIN PREFECT FLOW
@flow(name="DE06 Day 14 Scheduled Data Pipeline")
def day14_pipeline(force_failure=False):

    logger = get_run_logger()

    start_time = time.perf_counter()

    logger.info("DAY 14 PIPELINE STARTED")

    try:

        ingestion = ingest_task(force_failure)

        validation = validate_task()

        dbt_status = dbt_build_task()

        duration = time.perf_counter() - start_time

        exported_file = export_task(
            ingestion,
            validation,
            dbt_status,
            duration
        )

        logger.info("PIPELINE COMPLETED SUCCESSFULLY")
        logger.info("Total input rows: %d", ingestion["rows_in"])
        logger.info("Accepted rows: %d", validation["rows_out"])
        logger.info("Rejected rows: %d", validation["rows_rejected"])
        logger.info("Duration: %.2f seconds", duration)
        logger.info("Export file: %s", exported_file)

        return exported_file

    except Exception:
        logger.exception("ALERT: DAY 14 PIPELINE FAILED")
        raise


if __name__ == "__main__":
    day14_pipeline()
