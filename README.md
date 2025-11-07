# Renewable Energy Price Forecast Analytics

This project is focused on forecasting the prices of renewable energy using data-driven analytics and forecasting models. The repository provides tools to preprocess raw renewable energy datasets, perform analytics, and run forecasting models to predict future prices.

## Project Structure

- `main.py`: Entry point for basic testing and demonstrations (`print("Hello from ev-energy-optimization!")`).
- `run_preprocessing.py`: Script for preprocessing and cleaning renewable energy data.
- `run_forecast.py`: Script to run the price forecasting models.
- `src/`: Source code for the analytics and forecasting logic.
- `notebooks/`: Jupyter notebooks for exploratory data analysis and model development.
- `raw_data/`: Directory for storing original datasets.
- `cleaned_data/`: Directory for storing cleaned/processed data.
- `forecasts/`: Directory for saving forecast results and outputs.
- `logs/`: Logs generated during runs and experiments.
- `.python-version`: Python version specification for environment management.
- `pyproject.toml`: Project dependencies and Python build configurations.
- `.gitignore`: Standard git ignore settings.

## Getting Started

### Requirements

- Python (version specified in `.python-version`)
- Install dependencies via pip:

    ```bash
    pip install -r requirements.txt
    ```

    Or if using `pyproject.toml` and Poetry:

    ```bash
    poetry install
    ```

### Usage

1. **Preprocessing Data**
    ```bash
    python run_preprocessing.py
    ```

2. **Running Forecasts**
    ```bash
    python run_forecast.py
    ```

3. **Basic Run/Test**
    ```bash
    python main.py
    ```

### Directory Usage

- Place your raw datasets in the `raw_data/` folder.
- Processed/cleaned data is saved in `cleaned_data/`.
- Forecast results will be present in the `forecasts/` folder.
- Experiment and run logs are available in `logs/`.



---

**Author:** Vaibhav Koneti
