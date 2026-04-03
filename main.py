import logging
import pandas as pd
from sqlalchemy import create_engine

from etl.extract import extract
from etl.transform import transform
from etl.load import load
from etl.config import CONFIG

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def run_analysis():
    logging.info("Running analysis...")

    engine = create_engine(CONFIG["db_url"])

    query = """
    SELECT categories,
           AVG(average_rating) as avg_rating,
           COUNT(*) as book_count
    FROM books
    WHERE average_rating IS NOT NULL
    GROUP BY categories
    ORDER BY avg_rating DESC
    LIMIT 5;
    """

    df = pd.read_sql(query, engine)
    print("\nTop Categories by Rating:\n", df)

def run_pipeline():
    logging.info("Starting ETL pipeline...")

    try:
        raw_data = extract()
        df = transform(raw_data)
        load(df)
        run_analysis()

        logging.info("Pipeline completed successfully")

    except Exception as e:
        logging.error(f"Pipeline failed: {e}")

if __name__ == "__main__":
    run_pipeline()