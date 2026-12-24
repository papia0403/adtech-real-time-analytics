# AdTech Real-Time Data Analysis
# Advertising Event Generator

import csv
import random

from datetime import datetime, timedelta, timezone
from pathlib import Path


print("AdTech Advertising Event Generator Started!")

print("Preparing to generate advertising events...")

# Dataset Configuration

TOTAL_EVENTS = 15000

DATASET_DAYS = 7

EVENT_TYPES = [
    "impression",
    "click",
    "conversion"
]

# Advertiser Reference Data
ADVERTISERS = [
    {
        "advertiser_id": "ADV001",
        "advertiser_name": "StyleZone",
        "industry": "Fashion"
    },
    {
        "advertiser_id": "ADV002",
        "advertiser_name": "EduSpark",
        "industry": "Education"
    },
    {
        "advertiser_id": "ADV003",
        "advertiser_name": "TechNova",
        "industry": "Technology"
    }
]

print("Total Events:", TOTAL_EVENTS)
print("Dataset Duration:", DATASET_DAYS, "days")
print("Event Types:", EVENT_TYPES)

# Publisher Reference Data

PUBLISHERS = [
    {
        "publisher_id": "PUB001",
        "publisher_name": "DailyKhabar",
        "category": "News"
    },
    {
        "publisher_id": "PUB002",
        "publisher_name": "CricketLive",
        "category": "Sports"
    },
    {
        "publisher_id": "PUB003",
        "publisher_name": "TechReview",
        "category": "Technology"
    }
]


# Campaign Reference Data

CAMPAIGNS = [
    {
        "campaign_id": "CAMP001",
        "advertiser_id": "ADV001",
        "campaign_name": "Winter Fashion",
        "objective": "sales",
        "daily_budget": 5000
    },
    {
        "campaign_id": "CAMP002",
        "advertiser_id": "ADV001",
        "campaign_name": "Summer Collection",
        "objective": "traffic",
        "daily_budget": 4000
    },
    {
        "campaign_id": "CAMP003",
        "advertiser_id": "ADV002",
        "campaign_name": "Python Course",
        "objective": "leads",
        "daily_budget": 3000
    },
    {
        "campaign_id": "CAMP004",
        "advertiser_id": "ADV002",
        "campaign_name": "Data Analytics Course",
        "objective": "leads",
        "daily_budget": 3500
    },
    {
        "campaign_id": "CAMP005",
        "advertiser_id": "ADV003",
        "campaign_name": "Smartphone Launch",
        "objective": "sales",
        "daily_budget": 6000
    },
    {
        "campaign_id": "CAMP006",
        "advertiser_id": "ADV003",
        "campaign_name": "Laptop Promotion",
        "objective": "traffic",
        "daily_budget": 4500
    }
]

# Reference Data Verification

print("\n--- Reference Data Summary ---")

print("Total Advertisers:", len(ADVERTISERS))
print("Total Publishers:", len(PUBLISHERS))
print("Total Campaigns:", len(CAMPAIGNS))
print("Total Event Types:", len(EVENT_TYPES))


# Advertising Event Generation

def generate_ad_events():

    events = []

    start_time = datetime.now(timezone.utc) - timedelta(days=DATASET_DAYS)

    for i in range(TOTAL_EVENTS):

        campaign = random.choice(CAMPAIGNS)

        advertiser_id = campaign["advertiser_id"]

        publisher = random.choice(PUBLISHERS)

        event_type = random.choices(
            EVENT_TYPES,
            weights=[85, 12, 3],
            k=1
        )[0]

        event_timestamp = start_time + timedelta(
            seconds=random.randint(
                0,
                DATASET_DAYS * 24 * 60 * 60
            )
        )

        event = {
            "event_id": f"EVT{i + 1:05d}",
            "advertiser_id": advertiser_id,
            "campaign_id": campaign["campaign_id"],
            "publisher_id": publisher["publisher_id"],
            "event_type": event_type,
            "timestamp": event_timestamp.isoformat()
        }

        events.append(event)

    return events


# Generate Advertising Events

ad_events = generate_ad_events()

print("\n--- Advertising Event Generation ---")
print("Total Generated Events:", len(ad_events))
print("\nSample Events:")

for event in ad_events[:3]:
    print(event)

# Export Advertising Events to CSV

output_file = Path("data/raw/ad_events.csv")

output_file.parent.mkdir(parents=True, exist_ok=True)

with open(output_file, mode="w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=ad_events[0].keys()
    )

    writer.writeheader()
    writer.writerows(ad_events)

print("\n--- CSV Export Summary ---")
print("File Saved:", output_file)
print("Total Records Exported:", len(ad_events))