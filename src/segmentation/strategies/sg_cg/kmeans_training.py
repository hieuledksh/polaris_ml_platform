from databricks.sdk.runtime import spark
from sklearn.cluster import KMeans

def train_model(config: dict):

    # 1. get data configs
    catalog        = config['catalog']
    feature_schema = config['schemas']['processed_data']
    feature_table  = config['processed']['feature_table']
    feature_cols   = config['processed']['features']
    output_schema  = config['schemas']['ml_output']
    output_table   = config['output']['output_table']
    output_cols    = config['output']['cols']

    n_clusters   = config['segmentation_params']['n_clusters']
    random_state = config['segmentation_params']['random_state']
    algo         = config['segmentation_params']['algo']

    # 2. create necessary schemas
    spark.sql(f"CREATE SCHEMA IF NOT EXISTS {catalog}.{output_schema}")

    # 3. read feature data
    feature_df = spark.table(f"{catalog}.{feature_schema}.{feature_table}").toPandas()

    # 4. train KMeans on numeric feature columns only
    numeric_cols = [c for c in feature_cols if c not in ("pop_id", "team_id")]

    model = KMeans( 
        n_clusters=n_clusters, 
        random_state=random_state, 
        algorithm=algo
    )
    feature_df["segment"] = model.fit_predict(feature_df[numeric_cols])

    # 5. write output
    output_df = spark.createDataFrame(feature_df[output_cols])
    output_df.write.mode("overwrite").saveAsTable(f"{catalog}.{output_schema}.{output_table}")

    return model