# Book Analytics ETL Pipeline

## Overview
This project implements an end-to-end ETL pipeline that extracts book data from the Google Books API, transforms it using Python and Pandas, and loads it into a relational database for analysis.

## Features
- API data extraction with retry logic
- Data cleaning and transformation
- Relational database storage (SQLite)
- SQL-based analytics
- Modular, production-style structure

## Tech Stack
- Python
- Pandas
- SQLAlchemy
- SQLite

## How to Run
```bash
pip install -r requirements.txt
python main.py