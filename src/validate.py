from src.logger import logger

def validate_data(df):
    """
    Performs basic validation checks on the sales dataset.
    """

    logger.info("Starting data validation...")

    # Check for missing values
    missing = df.isnull().sum()

    print("\n===== Missing Values =====")
    print(missing)

    # Check duplicate OrderIDs
    duplicates = df["OrderID"].duplicated().sum()

    print(f"\nDuplicate OrderIDs: {duplicates}")

    # Negative quantities
    negative_qty = (df["Quantity"] < 0).sum()

    print(f"Negative Quantities: {negative_qty}")

    # Negative prices
    negative_price = (df["UnitPrice"] < 0).sum()

    print(f"Negative Prices: {negative_price}")

    logger.info("Validation completed.")