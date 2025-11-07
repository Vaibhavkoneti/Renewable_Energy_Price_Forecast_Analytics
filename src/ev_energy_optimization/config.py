from pathlib import Path

# Project directories
RAW_DATA_DIR = Path("raw_data")
CLEANED_DATA_DIR = Path("cleaned_data") 

# File names
INPUT_FILENAME = "Germany.csv"
OUTPUT_FILENAME = "Germany_prices_clean.csv"

# Timezone info (for fallback)
LOCAL_TIME_FALLBACK_OFFSET_HOURS = 1  # Germany: CET = UTC+1 (fallback)