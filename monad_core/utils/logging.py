"""
Logging utilities - Structured logging with loguru.
"""

from loguru import logger
import sys
from pathlib import Path


def setup_logging(log_level: str = "INFO", log_file: str = "monad.log"):
    """Setup structured logging."""
    # Remove default handler
    logger.remove()

    # Console handler
    logger.add(
        sys.stdout,
        format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
        level=log_level
    )

    # File handler
    log_path = Path(log_file)
    logger.add(
        log_path,
        format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {name}:{function}:{line} - {message}",
        level=log_level,
        rotation="10 MB",
        retention="1 week"
    )

    logger.info("Logging setup complete")


def get_logger(name: str):
    """Get a logger instance."""
    return logger.bind(name=name)