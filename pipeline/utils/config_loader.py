"""Load and resolve YAML configuration files for the pipeline."""

import yaml
import os

CONFIG_DIR = os.path.join(os.path.dirname(__file__), '..', 'config')


def load_config(config_name):
    """Load a YAML config file from the config/ directory."""
    filepath = os.path.join(CONFIG_DIR, f"{config_name}.yml")
    with open(filepath, 'r') as f:
        return yaml.safe_load(f)


def get_table_name(layer, table_key):
    """Get a table name from tables.yml by layer and key."""
    tables = load_config('tables')
    return tables['tables'][layer][table_key]


def get_source_config(source_name):
    """Get source definition from sources.yml."""
    sources = load_config('sources')
    return sources['sources'][source_name]


def get_storage_path(layer):
    """Get the storage path for a given layer (bronze/silver/gold)."""
    config = load_config('pipeline_config')
    return config['storage'][f'{layer}_path']
