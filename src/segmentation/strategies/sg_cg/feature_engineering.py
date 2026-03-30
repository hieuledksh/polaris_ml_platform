from databricks.sdk.runtime import spark
from pyspark.sql import functions as F

def create_feature(config: dict):

    # 1. get data configurations
    catalog        = config['catalog']
    feature_schema = config['schemas']['processed_data']
    feature_table  = config['processed']['feature_table']
    features       = config['processed']['features']

    full_table_name = f"{catalog}.{feature_schema}.{feature_table}"

    # 2. create necessary schemas
    spark.sql(f"CREATE SCHEMA IF NOT EXISTS {catalog}.{feature_schema}")

    # 3. read raw data
    raw_schema = config['schemas']['raw']
    raw_table = config['input']['table']
    raw_df = spark.table(f"{catalog}.{raw_schema}.{raw_table}")

    # 4. calculate features 
    feature_df = (
        raw_df
        .groupBy("pop_id", "team_id")
        .agg(
            F.sum("quantity").alias("quantity_stocks_pulled"),
            F.countDistinct("sku_id").alias("count_unique_skus")
        )
        .select(features)
    )

    # 5. write to table
    feature_df.write.mode("overwrite").saveAsTable(full_table_name)

    return feature_df