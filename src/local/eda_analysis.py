import pandas as pd

# Load the cleaned advertising event dataset
df = pd.read_csv("data/processed/clean_ad_events.csv")

# Display basic dataset information
print("Total Records:", len(df))
print("Total Columns:", len(df.columns))

print("\nDataset Preview:")
print(df.head())

# Analyze Event Types

event_counts = df["event_type"].value_counts()

print("\n--- Event Type Analysis ---")
print(event_counts)

# Calculate Event Type Percentages

event_percentage = (event_counts / len(df)) * 100

print("\n--- Event Percentage Analysis ---")
print(event_percentage.round(2))

# Calculate Click-Through Rate (CTR)

impressions = event_counts["impression"]
clicks = event_counts["click"]

ctr = (clicks / impressions) * 100

print("\n--- Click-Through Rate (CTR) ---")
print("Impressions:", impressions)
print("Clicks:", clicks)
print("CTR:", round(ctr, 2), "%")

# Calculate Conversion Rate

conversions = event_counts["conversion"]

conversion_rate = (conversions / clicks) * 100

print("\n--- Conversion Rate Analysis ---")
print("Total Clicks:", clicks)
print("Total Conversions:", conversions)
print("Conversion Rate:", round(conversion_rate, 2), "%")

# Campaign Performance Analysis

campaign_performance = df.groupby("campaign_id").agg(
    total_impressions=("event_type", lambda x: (x == "impression").sum()),
    total_clicks=("event_type", lambda x: (x == "click").sum()),
    total_conversions=("event_type", lambda x: (x == "conversion").sum())
)

print("\n--- Campaign Performance Analysis ---")
print(campaign_performance)

# Campaign-wise CTR and Conversion Rate

campaign_performance["CTR"] = (
    campaign_performance["total_clicks"] /
    campaign_performance["total_impressions"]
) * 100

campaign_performance["Conversion_Rate"] = (
    campaign_performance["total_conversions"] /
    campaign_performance["total_clicks"]
) * 100

print("\n--- Campaign-wise Performance Rates ---")
print(campaign_performance.round(2))

# Publisher Performance Analysis

publisher_performance = df.groupby("publisher_id").agg(
    total_impressions=("event_type", lambda x: (x == "impression").sum()),
    total_clicks=("event_type", lambda x: (x == "click").sum()),
    total_conversions=("event_type", lambda x: (x == "conversion").sum())
)

print("\n--- Publisher Performance Analysis ---")
print(publisher_performance)


# Publisher-wise CTR and Conversion Rate

publisher_performance["CTR"] = (
    publisher_performance["total_clicks"] /
    publisher_performance["total_impressions"]
) * 100

publisher_performance["Conversion_Rate"] = (
    publisher_performance["total_conversions"] /
    publisher_performance["total_clicks"]
) * 100

print("\n--- Publisher Performance Rates ---")
print(publisher_performance.round(2))


# Daily Advertising Event Analysis

df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)

df["date"] = df["timestamp"].dt.date

daily_performance = df.groupby("date").agg(
    total_impressions=("event_type", lambda x: (x == "impression").sum()),
    total_clicks=("event_type", lambda x: (x == "click").sum()),
    total_conversions=("event_type", lambda x: (x == "conversion").sum())
)

print("\n--- Daily Advertising Performance ---")
print(daily_performance)

# Daily CTR and Conversion Rate Analysis

daily_performance["CTR"] = (
    daily_performance["total_clicks"] /
    daily_performance["total_impressions"]
) * 100

daily_performance["Conversion_Rate"] = (
    daily_performance["total_conversions"] /
    daily_performance["total_clicks"]
) * 100

print("\n--- Daily Performance Rates ---")
print(daily_performance.round(2))