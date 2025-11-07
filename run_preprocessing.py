# run_preprocessing.py
from src.ev_energy_optimization.load_data import load_raw_data
from src.ev_energy_optimization.preprocess import preprocess_data
from src.ev_energy_optimization.save_data import save_cleaned_data
from src.ev_energy_optimization.logger import setup_logger

# Set up main logger (with optional file logging)
logger = setup_logger(log_file="logs/preprocessing.log")

def main():
    logger.info("🚀 Starting data preprocessing pipeline...")
    
    try:
        df_raw = load_raw_data()
        df_clean = preprocess_data(df_raw)
        save_cleaned_data(df_clean)
        logger.info("✅ Preprocessing pipeline completed successfully!")
    except Exception as e:
        logger.error(f"❌ Pipeline failed with error: {e}", exc_info=True)
        raise

if __name__ == "__main__":
    main()