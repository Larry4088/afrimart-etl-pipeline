import pandas as pd
from src.logger import logger

def extract_data(file_path):

    logger.info("Reading CSV file...")

    df = pd.read_csv(file_path)

    logger.info(f"Loaded {len(df)} rows successfully.")

    return df