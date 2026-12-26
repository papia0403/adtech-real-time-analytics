#Loads ad events from the local PostgreSQL database.

#Connection settings come from the project's existing .env file. This file only runs a SELECT, so it never changes the database.

import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import URL, create_engine, text

PROJECT_ROOT = Path(__file__).resolve().parents[2]
REQUIRED_SETTINGS = ["DB_HOST", "DB_PORT", "DB_NAME", "DB_USER", "DB_PASSWORD"]

EVENTS_QUERY = text(
    """
    SELECT event_id, advertiser_id, campaign_id, publisher_id,
           event_type, event_timestamp
    FROM ad_events
    """
)

# The database stores only IDs. These names come from the reference data in
# src/local/ad_event_generator.py.
NAMES = {
    "ADV001": "StyleZone",
    "ADV002": "EduSpark",
    "ADV003": "TechNova",
    "CAMP001": "Winter Fashion",
    "CAMP002": "Summer Collection",
    "CAMP003": "Python Course",
    "CAMP004": "Data Analytics Course",
    "CAMP005": "Smartphone Launch",
    "CAMP006": "Laptop Promotion",
    "PUB001": "DailyKhabar",
    "PUB002": "CricketLive",
    "PUB003": "TechReview",
}


def display_name(item_id: str) -> str:
    #Return the readable name for an ID, or the ID itself if unknown.
    return NAMES.get(item_id, item_id)


def load_events() -> pd.DataFrame:
    #Return every row of ad_events as a DataFrame.
    load_dotenv(PROJECT_ROOT / ".env")
    missing = [name for name in REQUIRED_SETTINGS if not os.getenv(name)]
    if missing:
        raise RuntimeError(f"Missing settings in .env: {', '.join(missing)}")

    engine = create_engine(
        URL.create(
            "postgresql+psycopg2",
            username=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            host=os.getenv("DB_HOST"),
            port=int(os.getenv("DB_PORT")),
            database=os.getenv("DB_NAME"),
        ),
        connect_args={"connect_timeout": 5},
    )
    try:
        with engine.connect() as connection:
            events = pd.read_sql(EVENTS_QUERY, connection)
    finally:
        engine.dispose()

    events["event_timestamp"] = pd.to_datetime(events["event_timestamp"], utc=True)
    return events


if __name__ == "__main__":
    loaded = load_events()
    print(f"Loaded {len(loaded):,} events from PostgreSQL.")