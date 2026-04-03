import pandas as pd
import logging

def transform(items):
    logging.info("Transforming data...")

    records = []

    for item in items:
        volume = item.get("volumeInfo", {})

        records.append({
            "title": volume.get("title"),
            "authors": ", ".join(volume.get("authors", [])) if volume.get("authors") else None,
            "published_date": volume.get("publishedDate"),
            "categories": ", ".join(volume.get("categories", [])) if volume.get("categories") else None,
            "average_rating": volume.get("averageRating"),
            "ratings_count": volume.get("ratingsCount")
        })

    df = pd.DataFrame(records)

    if df.empty:
        raise ValueError("No data extracted")

    df = df.dropna(subset=["title"])
    df = df.drop_duplicates(subset=["title"])

    df["average_rating"] = pd.to_numeric(df["average_rating"], errors="coerce")
    df["ratings_count"] = pd.to_numeric(df["ratings_count"], errors="coerce")

    logging.info(f"Transformed {len(df)} records")
    return df