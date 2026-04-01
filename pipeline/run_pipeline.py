# Databricks notebook source
# COMMAND ----------
# MAGIC %md
# MAGIC # Master Pipeline Orchestrator
# MAGIC Runs the full medallion pipeline: Bronze -> Silver -> Gold.

# COMMAND ----------
import subprocess
import sys
import os


def run_layer(script_path, layer_name):
    print(f"\n{'='*60}")
    print(f"  Starting {layer_name} Layer")
    print(f"{'='*60}\n")
    result = subprocess.run(
        [sys.executable, script_path],
        capture_output=True, text=True
    )
    print(result.stdout)
    if result.returncode != 0:
        print(f"FAILED: {layer_name} layer\n{result.stderr}")
        sys.exit(1)


if __name__ == "__main__":
    base_dir = os.path.dirname(os.path.abspath(__file__))
    run_layer(os.path.join(base_dir, "bronze", "run_bronze.py"), "Bronze")
    run_layer(os.path.join(base_dir, "silver", "run_silver.py"), "Silver")
    run_layer(os.path.join(base_dir, "gold", "run_gold.py"), "Gold")
    print("\n=== Full pipeline complete ===")
