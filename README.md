# AfriMart ETL Pipeline

My first Data Engineering project built with Python and Pandas.

## Project Overview

This project demonstrates a simple ETL (Extract, Transform, Load) pipeline that reads sales data from a CSV file, validates it, and logs pipeline activities.

The goal is to understand how real-world data pipelines are structured before working with larger datasets and cloud technologies.

## Features

- Read CSV files using Pandas
- Modular project structure
- Data validation
- Error handling using try/except
- Pipeline logging
- Reusable Python modules

## Project Structure

```
afrimart-etl-pipeline/
│
├── config/
├── data/
│   └── afrimart_sales.csv
├── logs/
├── src/
│   ├── extract.py
│   ├── validate.py
│   └── logger.py
├── tests/
├── etl.py
├── requirements.txt
└── README.md
```

## Technologies Used

- Python
- Pandas
- Logging
- VS Code
- Git
- GitHub

## How to Run

1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/afrimart-etl-pipeline.git
```

2. Navigate into the project

```bash
cd afrimart-etl-pipeline
```

3. Install dependencies

```bash
pip install -r requirements.txt
```

4. Run the pipeline

```bash
python etl.py
```

## Learning Outcomes

Through this project I learned:

- Project organization
- Python modules and imports
- Reading CSV files with Pandas
- Basic ETL pipeline design
- Data validation
- Logging
- Error handling

## Author

Larry Omondi

Aspiring Data Engineer