"""Spark session management, Delta table I/O, and SQL execution utilities."""

from pyspark.sql import SparkSession, DataFrame
from pyspark.sql.types import StructType, StructField, StringType


def get_spark_session():
    """Create or get a SparkSession with Delta Lake support."""
    from pipeline.utils.config_loader import load_config
    config = load_config('pipeline_config')
    spark_conf = config['spark']['config']

    builder = (
        SparkSession.builder
        .appName(config['spark']['app_name'])
        .master(config['spark']['master'])
        .config("spark.jars.packages", "io.delta:delta-spark_2.12:3.1.0")
    )
    for key, value in spark_conf.items():
        builder = builder.config(key, value)

    return builder.getOrCreate()


def build_schema(schema_config):
    """Build a StructType from the schema list in sources.yml.
    All fields are StringType (type casting happens in Silver SQL).
    """
    return StructType([
        StructField(col['name'], StringType(), True)
        for col in schema_config
    ])


def read_csv_source(spark, source_config):
    """Read a CSV source based on its config from sources.yml."""
    schema = build_schema(source_config['schema'])
    reader = spark.read.schema(schema)
    for opt_key, opt_val in source_config.get('options', {}).items():
        reader = reader.option(opt_key, str(opt_val))
    return reader.csv(source_config['path'])


def write_delta(df, path, mode="overwrite"):
    """Write a DataFrame as a Delta table."""
    df.write.format("delta").mode(mode).save(path)


def read_delta(spark, path):
    """Read a Delta table from the given path."""
    return spark.read.format("delta").load(path)


def execute_sql_file(spark, sql_path):
    """Read a .sql file and execute it via Spark SQL."""
    with open(sql_path, 'r') as f:
        sql = f.read()
    return spark.sql(sql)


def register_delta_as_view(spark, delta_path, view_name):
    """Load a Delta table and register it as a temp view for SQL queries."""
    df = read_delta(spark, delta_path)
    df.createOrReplaceTempView(view_name)
