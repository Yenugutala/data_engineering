# Databricks notebook source
# COMMAND ----------
# MAGIC %md
# MAGIC # Run Silver Layer
# MAGIC Registers Bronze Delta tables as views, executes SQL transformations
# MAGIC in dependency order, and writes results to Silver Delta tables.

# COMMAND ----------
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from pipeline.utils.config_loader import get_table_name, get_storage_path
from pipeline.utils.spark_utils import (
    get_spark_session, register_delta_as_view,
    execute_sql_file, write_delta
)
from pipeline.utils.logger import get_logger

# COMMAND ----------
logger = get_logger("silver")


def run_silver():
    spark = get_spark_session()
    silver_dir = os.path.dirname(os.path.abspath(__file__))
    bronze_base = get_storage_path("bronze")
    silver_base = get_storage_path("silver")

    # Register all Bronze tables as temp views
    for table_key in ["customers", "products", "orders", "order_items"]:
        bronze_name = get_table_name("bronze", table_key)
        delta_path = os.path.join(bronze_base, bronze_name)
        register_delta_as_view(spark, delta_path, bronze_name)
        logger.info(f"Registered view: {bronze_name}")

    # Execute Silver SQL files in dependency order:
    # - customers and products have no silver dependencies
    # - orders depends on silver_customers
    # - order_items depends on silver_orders and silver_products
    execution_order = [
        ("clean_customers.sql", "customers"),
        ("clean_products.sql", "products"),
        ("clean_orders.sql", "orders"),
        ("clean_order_items.sql", "order_items"),
    ]

    for sql_file, table_key in execution_order:
        sql_path = os.path.join(silver_dir, sql_file)
        silver_name = get_table_name("silver", table_key)
        output_path = os.path.join(silver_base, silver_name)

        logger.info(f"Executing: {sql_file}")
        result_df = execute_sql_file(spark, sql_path)
        write_delta(result_df, output_path)

        # Register result as view so downstream SQL can reference it
        register_delta_as_view(spark, output_path, silver_name)
        logger.info(f"Silver {silver_name}: {result_df.count()} rows written")

    print("=== Silver layer complete ===")


if __name__ == "__main__":
    run_silver()
