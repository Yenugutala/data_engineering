# Databricks notebook source
# COMMAND ----------
# MAGIC %md
# MAGIC # Run Gold Layer
# MAGIC Registers Silver Delta tables as views, executes Gold SQL
# MAGIC aggregations, and writes results to Gold Delta tables.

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
logger = get_logger("gold")


def run_gold():
    spark = get_spark_session()
    gold_dir = os.path.dirname(os.path.abspath(__file__))
    silver_base = get_storage_path("silver")
    gold_base = get_storage_path("gold")

    # Register all Silver tables as temp views
    for table_key in ["customers", "products", "orders", "order_items"]:
        silver_name = get_table_name("silver", table_key)
        delta_path = os.path.join(silver_base, silver_name)
        register_delta_as_view(spark, delta_path, silver_name)
        logger.info(f"Registered view: {silver_name}")

    # Execute Gold SQL files: dimensions first, then facts, then KPIs
    execution_order = [
        ("dim_customers.sql", "dim_customers"),
        ("dim_products.sql", "dim_products"),
        ("fact_orders.sql", "fact_orders"),
        ("kpi_daily_revenue.sql", "kpi_daily_revenue"),
        ("kpi_customer_ltv.sql", "kpi_customer_ltv"),
        ("kpi_product_performance.sql", "kpi_product_performance"),
    ]

    for sql_file, table_key in execution_order:
        sql_path = os.path.join(gold_dir, sql_file)
        gold_name = get_table_name("gold", table_key)
        output_path = os.path.join(gold_base, gold_name)

        logger.info(f"Executing: {sql_file}")
        result_df = execute_sql_file(spark, sql_path)
        write_delta(result_df, output_path)

        register_delta_as_view(spark, output_path, gold_name)
        logger.info(f"Gold {gold_name}: {result_df.count()} rows written")

    print("=== Gold layer complete ===")


if __name__ == "__main__":
    run_gold()
