# src/ev_energy_optimization/forecast.py
from prophet import Prophet
import pandas as pd
from pathlib import Path
from .config import CLEANED_DATA_DIR, OUTPUT_FILENAME
from .logger import setup_logger

logger = setup_logger()

def load_cleaned_data(filepath: str = None) -> pd.DataFrame:
    """
    Load the cleaned electricity price dataset.
    Handles both cases: Datetime_UTC as a column or as an unnamed index.
    """
    if filepath is None:
        filepath = CLEANED_DATA_DIR / OUTPUT_FILENAME

    df = pd.read_csv(filepath)

    # Handle possible index naming issue
    if 'Datetime_UTC' not in df.columns:
        if 'Unnamed: 0' in df.columns:
            df.rename(columns={'Unnamed: 0': 'Datetime_UTC'}, inplace=True)
        else:
            raise ValueError("❌ No Datetime_UTC column found in cleaned data.")

    # Parse datetimes
    df['Datetime_UTC'] = pd.to_datetime(df['Datetime_UTC'])
    df['Datetime_Local'] = pd.to_datetime(df['Datetime_Local'])

    # Sort and set UTC as index
    df = df.set_index('Datetime_UTC').sort_index()
    logger.info(f"✅ Loaded cleaned data: {len(df)} rows, {df.index.min()} → {df.index.max()}")

    return df


def forecast_next_24h(df: pd.DataFrame, country: str = "Germany") -> pd.DataFrame:
    """
    Forecast the next 24 hours of electricity price using Prophet.
    Uses local hour as an extra regressor to improve daily pattern accuracy.
    """

    logger.info(f"🚀 Starting 24-hour forecast for {country}...")

    # Prepare Prophet input
    prophet_df = df[['Price (EUR/MWhe)', 'Datetime_Local']].reset_index()
    prophet_df.rename(columns={'Datetime_UTC': 'ds', 'Price (EUR/MWhe)': 'y'}, inplace=True)

    # Prophet prefers timezone-naive datetimes
    prophet_df['ds'] = prophet_df['ds'].dt.tz_localize(None)
    prophet_df['local_hour'] = prophet_df['Datetime_Local'].dt.hour
    prophet_df.drop(columns=['Datetime_Local'], inplace=True)

    # Initialize Prophet model
    model = Prophet(
        daily_seasonality=False,  # We manually model this with local_hour
        weekly_seasonality=True,
        yearly_seasonality=True,
        interval_width=0.95
    )
    model.add_regressor('local_hour')

    # Fit model
    model.fit(prophet_df)
    logger.info("✅ Prophet model training complete.")

    # Create future dataframe for next 24h
    future = model.make_future_dataframe(periods=24, freq='h', include_history=True)

    # Ensure 'ds' is datetime
    if not pd.api.types.is_datetime64_any_dtype(future['ds']):
        future['ds'] = pd.to_datetime(future['ds'], errors='coerce')

    # Temporary UTC localization only for deriving local hour
    future_temp = future['ds'].dt.tz_localize('UTC')
    local_time = future_temp.dt.tz_convert('Europe/Berlin')

    # Add local hour regressor
    future['local_hour'] = local_time.dt.hour

    # Prophet requires tz-naive 'ds' → remove timezone info
    future['ds'] = future['ds'].dt.tz_localize(None)

    # Forecast
    forecast = model.predict(future)

    next_24 = forecast[['ds', 'yhat', 'yhat_lower', 'yhat_upper']].tail(24)
    next_24.set_index('ds', inplace=True)
    next_24.index.name = 'Forecast_UTC'

    logger.info(f"✅ Forecast generated for next 24h ({len(next_24)} points).")

    return next_24
