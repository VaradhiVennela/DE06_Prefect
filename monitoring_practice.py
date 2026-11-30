
import logging
from prefect import flow, task
from prefect.logging import get_run_logger

# Configure normal Python logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


@task(retries=2, retry_delay_seconds=2)
def extract_data(force_failure=False):
    logger = get_run_logger()

    logger.info("EXTRACT TASK STARTED")

    if force_failure:
        logger.error("Simulated extraction failure!")
        raise ValueError("Source data unavailable")

    data = [
        {"id": 1, "amount": 600},
        {"id": 2, "amount": 750},
        {"id": 3, "amount": 400},
        {"id": 4, "amount": 900},
        {"id": 5, "amount": 300}
    ]

    logger.info("Extracted rows: %d", len(data))
    return data


@task
def transform_data(data):
    logger = get_run_logger()

    logger.info("TRANSFORM TASK STARTED")

    transformed = [
        row for row in data if row["amount"] >= 500
    ]

    logger.info("Transformed rows: %d", len(transformed))
    return transformed


@task
def load_data(data):
    logger = get_run_logger()

    logger.info("LOAD TASK STARTED")

    loaded_count = len(data)

    logger.info("Loaded rows: %d", loaded_count)

    return loaded_count


@flow(name="Monitored ETL Pipeline")
def monitored_etl(force_failure=False):
    logger = get_run_logger()

    logger.info("ETL PIPELINE STARTED")

    try:
        extracted = extract_data(force_failure)
        transformed = transform_data(extracted)
        loaded = load_data(transformed)

        # Pipeline metrics
        logger.info("PIPELINE METRICS")
        logger.info("Extracted: %d", len(extracted))
        logger.info("Transformed: %d", len(transformed))
        logger.info("Loaded: %d", loaded)

        logger.info("ETL PIPELINE COMPLETED SUCCESSFULLY")

    except Exception as error:
        logger.error("ALERT: ETL PIPELINE FAILED!")
        logger.exception("Failure details: %s", error)

        raise


if __name__ == "__main__":

    # Set True to test failure and automatic retries
    monitored_etl(force_failure=False)
