# Databricks notebook source
# COMMAND ----------
# MAGIC %md
# MAGIC # Bronze: Ingest Customers
# MAGIC Reads raw customers.csv and writes to Delta table as-is.

# COMMAND ----------
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from pipeline.utils.config_loader import get_source_config, get_table_name, get_storage_path
from pipeline.utils.spark_utils import get_spark_session, read_csv_source, write_delta
from pipeline.utils.logger import get_logger
from pyspark.sql import functions as F

# COMMAND ----------
logger = get_logger("bronze.customers")

# COMMAND ----------
spark = get_spark_session()

# COMMAND ----------
source_config = get_source_config("customers")
logger.info(f"Ingesting from: {source_config['path']}")

# COMMAND ----------
df_raw = read_csv_source(spark, source_config)

# COMMAND ----------
# Add ingestion metadata (standard bronze pattern)
df_bronze = (
    df_raw
    .withColumn("_ingestion_timestamp", F.current_timestamp())
    .withColumn("_source_file", F.lit(source_config['path']))
)

# COMMAND ----------
bronze_path = os.path.join(get_storage_path("bronze"), get_table_name("bronze", "customers"))
write_delta(df_bronze, bronze_path)
logger.info(f"Bronze customers written to: {bronze_path}")
logger.info(f"Row count: {df_bronze.count()}")
