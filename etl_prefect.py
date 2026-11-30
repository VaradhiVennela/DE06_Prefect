
from prefect import flow, task


@task
def extract():
    data = [
        {"id": 1, "amount": 500},
        {"id": 2, "amount": 700},
        {"id": 3, "amount": 300},
        {"id": 4, "amount": 900},
        {"id": 5, "amount": 600}
    ]

    print("EXTRACT TASK")
    print("Extracted row count:", len(data))

    return data


@task(retries=2, retry_delay_seconds=2)
def transform(data):
    cleaned_data = [
        row for row in data
        if row["amount"] >= 500
    ]

    print("TRANSFORM TASK")
    print("Transformed row count:", len(cleaned_data))

    return cleaned_data


@task
def load(data):
    print("LOAD TASK")
    print("Loaded row count:", len(data))
    print("Prefect ETL completed successfully!")


@flow(name="Three Task ETL Pipeline")
def etl_pipeline():
    extracted_data = extract()
    transformed_data = transform(extracted_data)
    load(transformed_data)


if __name__ == "__main__":
    etl_pipeline()
