# run_forecast.py
import os
from src.ev_energy_optimization.forecast import load_cleaned_data, forecast_next_24h
from src.ev_energy_optimization.logger import setup_logger

logger = setup_logger()

def main():
    logger.info("⚡ Running 24-hour electricity price forecast...")

    # Load data
    df = load_cleaned_data()

    # Forecast
    next_24 = forecast_next_24h(df, country="Germany")

    # Display
    print("\n📈 Next 24-Hour Price Forecast (EUR/MWh):")
    print(next_24[['yhat']].round(2))

    # Save results
    os.makedirs("forecasts", exist_ok=True)
    output_path = "forecasts/next_24h_forecast.csv"
    next_24.to_csv(output_path)
    logger.info(f"💾 Forecast saved to {output_path}")
    print(f"\n✅ Forecast successfully saved to {output_path}")

if __name__ == "__main__":
    main()
