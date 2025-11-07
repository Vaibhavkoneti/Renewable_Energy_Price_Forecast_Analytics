# src/load_data.py
import pandas as pd
from .config import RAW_DATA_DIR, INPUT_FILENAME
from .logger import setup_logger

logger = setup_logger()

def load_raw_data() -> pd.DataFrame:
    """Load raw electricity price data from CSV."""
    file_path = RAW_DATA_DIR / INPUT_FILENAME
    df = pd.read_csv(file_path)
    logger.info(f"Loaded raw data from {file_path}. Shape: {df.shape}")
    return df