from databricks.sdk.runtime import spark
import random

def ingest(config: dict):

    # 1. get data configurations
    catalog            = config['catalog']
    ingestion_schema   = config['schemas']['raw']
    ingestion_table    = config['input']['table']
    ingested_data_cols = config['input']['cols']

    full_table_name = f"{catalog}.{ingestion_schema}.{ingestion_table}"

    # 2. create necessary schemas
    spark.sql(f"CREATE SCHEMA IF NOT EXISTS {catalog}.{ingestion_schema}")
    
    # 3. ingest data
    random.seed(123)
    n = 500
    data = {
        "pop_id": [random.randint(1, 4) for _ in range(n)],
        "sku_id": [random.randint(1, 10) for _ in range(n)],
        "team_id": [random.randint(1, 2) for _ in range(n)],
        "quantity": [random.randint(1, 200) for _ in range(n)]
    }
    raw_df = spark.createDataFrame([dict(zip(ingested_data_cols, row)) for row in zip(*data.values())])

    # 4. write to table
    raw_df.write.mode("overwrite").saveAsTable(full_table_name)

    return raw_df