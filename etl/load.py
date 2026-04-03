from sqlalchemy import create_engine
import logging
from .config import CONFIG

def load(df):
    logging.info("Loading data into database...")

    engine = create_engine(CONFIG["db_url"])

    try:
        df.to_sql("books", engine, if_exists="replace", index=False)
        logging.info("Data loaded successfully")
    except Exception as e:
        logging.error(f"Load failed: {e}")
        raise