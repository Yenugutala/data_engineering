"""Structured logging utility configured from pipeline_config.yml."""

import logging
from pipeline.utils.config_loader import load_config


def get_logger(name):
    """Create a configured logger instance."""
    config = load_config('pipeline_config')
    log_config = config.get('logging', {})

    logger = logging.getLogger(name)
    logger.setLevel(getattr(logging, log_config.get('level', 'INFO')))

    if not logger.handlers:
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            log_config.get('format', '%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger
