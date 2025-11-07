# src/save_data.py
import pandas as pd

from .config import CLEANED_DATA_DIR, OUTPUT_FILENAME
from .logger import setup_logger


logger = setup_logger()

def save_cleaned_data(df: pd.DataFrame) -> None:
    """Save cleaned DataFrame to CSV WITH UTC index."""
    CLEANED_DATA_DIR.mkdir(exist_ok=True)
    output_path = CLEANED_DATA_DIR / OUTPUT_FILENAME
    df.to_csv(output_path, index=True)  # ← index=True (default, but explicit)
    logger.info(f"Saved cleaned data to {output_path} (with UTC index)")