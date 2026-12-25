
import os
import pandas as pd
import psycopg2
from dotenv import load_dotenv
from io import StringIO

# Load environment variables
load_dotenv()

# Read clean dataset
df = pd.read_csv("data/processed/clean_ad_events.csv")

# Rename timestamp column to match PostgreSQL table
df.rename(columns={"timestamp": "event_timestamp"}, inplace=True)

# Convert DataFrame into CSV format in memory
csv_buffer = StringIO()
df.to_csv(csv_buffer, index=False, header=False)
csv_buffer.seek(0)

connection = None

try:
    # Connect to PostgreSQL
    connection = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

    cursor = connection.cursor()

    # Import records using PostgreSQL COPY
    cursor.copy_expert(
        """
        COPY ad_events (
            event_id,
            advertiser_id,
            campaign_id,
            publisher_id,
            event_type,
            event_timestamp
        )
        FROM STDIN WITH (FORMAT CSV)
        """,
        csv_buffer
    )

    connection.commit()

    print("Data imported successfully!")
    print("Total records imported:", len(df))

except Exception as error:
    if connection:
        connection.rollback()

    print("Data import failed!")
    print("Error:", error)

finally:
    if connection:
        connection.close()
