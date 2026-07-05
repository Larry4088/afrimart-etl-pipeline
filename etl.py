from src.extract import extract_data
from src.validate import validate_data
from src.logger import logger

def main():

    logger.info("Pipeline Started")

    try:

        sales_df = extract_data("data/afrimart_sales.csv")

        validate_data(sales_df)


        logger.info("Pipeline Finished Successfully")

    except FileNotFoundError:

        logger.error("Sales file not found.")

        print(" Sales file missing.")

if __name__ == "__main__":
    main()