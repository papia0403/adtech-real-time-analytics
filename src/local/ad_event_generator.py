# AdTech Real-Time Data Analysis
# Advertising Event Generator

import csv
import random

from datetime import datetime, timedelta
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

