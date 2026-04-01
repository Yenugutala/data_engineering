# Databricks notebook source
# COMMAND ----------
# MAGIC %md
# MAGIC # Run Bronze Layer
# MAGIC Orchestrates all Bronze ingestion scripts in sequence.

# COMMAND ----------
import subprocess
import sys
import os

scripts = [
    "ingest_customers.py",
    "ingest_products.py",
    "ingest_orders.py",
    "ingest_order_items.py",
]


def run_bronze():
    bronze_dir = os.path.dirname(os.path.abspath(__file__))
    for script in scripts:
        path = os.path.join(bronze_dir, script)
        print(f"--- Running {script} ---")
        result = subprocess.run([sys.executable, path], capture_output=True, text=True)
        print(result.stdout)
        if result.returncode != 0:
            print(f"ERROR in {script}:\n{result.stderr}")
            sys.exit(1)
    print("=== Bronze layer complete ===")


if __name__ == "__main__":
    run_bronze()
