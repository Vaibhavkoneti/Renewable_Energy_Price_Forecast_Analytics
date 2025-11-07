# src/logger.py
import logging
import sys
from pathlib import Path

def setup_logger(name: str = "data_preprocessing", log_file: str = None, level=logging.INFO):
    """
    Set up a reusable logger.
    
    Args:
        name: Logger name
        log_file: Optional file to write logs to (e.g., "logs/preprocessing.log")
        level: Logging level (INFO, DEBUG, etc.)
    """
    logger = logging.getLogger(name)
    logger.setLevel(level)
    
    # Avoid adding handlers multiple times in Jupyter or reloads
    if logger.hasHandlers():
        logger.handlers.clear()

    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(level)
    console_formatter = logging.Formatter(
        fmt="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )
    console_handler.setFormatter(console_formatter)
    logger.addHandler(console_handler)

    # File handler (optional)
    if log_file:
        log_path = Path(log_file).parent
        log_path.mkdir(exist_ok=True)
        file_handler = logging.FileHandler(log_file)
        file_handler.setLevel(level)
        file_handler.setFormatter(console_formatter)
        logger.addHandler(file_handler)

    return logger