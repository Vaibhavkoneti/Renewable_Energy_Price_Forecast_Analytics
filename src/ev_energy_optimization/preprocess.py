# src/preprocess.py

import pandas as pd
from .config import LOCAL_TIME_FALLBACK_OFFSET_HOURS
from .logger import setup_logger

logger = setup_logger()

def preprocess_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Cleans and standardizes the electricity price dataset.
    Handles 'Unnamed: 0' as UTC time column.
    Ensures continuous hourly UTC index and fills missing data.
    """
    logger.info("✅ Starting data preprocessing...")

    # --- Step 0: Rename 'Unnamed: 0' to 'Datetime_UTC' ---
    if 'Unnamed: 0' in df.columns:
        df.rename(columns={'Unnamed: 0': 'Datetime_UTC'}, inplace=True)
        logger.info("🩹 Renamed 'Unnamed: 0' → 'Datetime_UTC'")

    # --- Step 1: Convert time columns to datetime ---
    df['Datetime_UTC'] = pd.to_datetime(df['Datetime_UTC'])
    df['Datetime_Local'] = pd.to_datetime(df['Datetime_Local'])

    # --- Step 2: Set UTC as index (unique, no DST ambiguity) ---
    df = df.set_index('Datetime_UTC').sort_index()
    logger.info(f"Loaded data. Shape: {df.shape}")
    logger.info(f"Time range (UTC): {df.index.min()} → {df.index.max()}")

    # --- Step 3: Create full hourly UTC range ---
    full_utc_range = pd.date_range(
        start=df.index.min(),
        end=df.index.max(),
        freq='h',  # lowercase to avoid warning
        tz=None
    )
    logger.info(f"Expected hours (UTC): {len(full_utc_range)} | Actual rows: {len(df)}")

    # --- Step 4: Reindex for continuous hourly data ---
    df_clean = df.reindex(full_utc_range)

    # --- Step 5: Fill missing price values (forward/backward fill) ---
    df_clean['Price (EUR/MWhe)'] = df_clean['Price (EUR/MWhe)'].ffill().bfill()

    # --- Step 6: Fill missing local times using fallback offset ---
    missing_mask = df_clean['Datetime_Local'].isna()
    if missing_mask.any():
        df_clean.loc[missing_mask, 'Datetime_Local'] = (
            df_clean.index[missing_mask] + pd.Timedelta(hours=LOCAL_TIME_FALLBACK_OFFSET_HOURS)
        )

    # --- Step 7: Log results ---
    missing_prices = df_clean['Price (EUR/MWhe)'].isna().sum()
    missing_local = df_clean['Datetime_Local'].isna().sum()
    logger.info(f"✅ After cleaning: Missing prices = {missing_prices}, Missing local times = {missing_local}")

    return df_clean
