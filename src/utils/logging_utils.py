"""Simple central logging setup used across the framework."""

from __future__ import annotations

import logging
import os

from src.utils.env_loader import load_environment


_LOGGING_CONFIGURED = False


def get_logger(name: str) -> logging.Logger:
    """Return a configured logger.

    The first call configures logging for the whole process. Later calls just
    return a named logger.
    """
    global _LOGGING_CONFIGURED

    if not _LOGGING_CONFIGURED:
        load_environment()
        log_level = os.getenv("LOG_LEVEL", "INFO").upper()
        logging.basicConfig(
            level=getattr(logging, log_level, logging.INFO),
            format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        )
        _LOGGING_CONFIGURED = True

    return logging.getLogger(name)
