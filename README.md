# E-Commerce Medallion Data Pipeline

A Databricks-style Bronze/Silver/Gold medallion architecture pipeline for e-commerce data.

## Architecture

```
CSV Sources → [Bronze: Python Ingestion] → [Silver: SQL Cleaning] → [Gold: SQL Aggregations]
```

- **Bronze**: Raw CSV ingestion via Python. Data stored as-is with ingestion metadata.
- **Silver**: SQL transformations — deduplication, type casting, null handling, FK validation.
- **Gold**: SQL aggregations — dimensions, fact tables, and business KPIs.

## Prerequisites

- Python 3.9+
- Java 8+ (required for PySpark)

## Quick Start

```bash
# Install dependencies
pip install -r pipeline/requirements.txt

# Run the full pipeline
cd data_engineering
python -m pipeline.run_pipeline
```

## Project Structure

```
pipeline/
├── config/              # YAML configuration
│   ├── pipeline_config.yml   # Spark settings, storage paths
│   ├── sources.yml           # CSV source definitions
│   └── tables.yml            # Table name registry
├── data/                # Sample e-commerce CSV data
├── utils/               # Shared utilities
│   ├── config_loader.py      # YAML config reader
│   ├── spark_utils.py        # Spark/Delta helpers
│   └── logger.py             # Logging setup
├── bronze/              # Python ingestion scripts
├── silver/              # SQL transformation scripts
├── gold/                # SQL aggregation scripts
└── run_pipeline.py      # Master orchestrator
```

## Sample Data

| Table | Rows | Notes |
|-------|------|-------|
| customers | 20 | Includes duplicates and null emails |
| products | 15 | Includes null category and negative price |
| orders | 30 | Includes duplicates and orphan FKs |
| order_items | 60 | 1-4 items per order |

## Gold Layer KPIs

- **Daily Revenue**: Revenue aggregation by date for completed orders
- **Customer LTV**: Lifetime value per customer ranked by spend
- **Product Performance**: Sales ranking within categories
