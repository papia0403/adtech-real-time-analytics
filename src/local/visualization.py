
import pandas as pd
import matplotlib.pyplot as plt 

# Load Clean Advertising Dataset
df = pd.read_csv("data/processed/clean_ad_events.csv")

# Convert timestamp into datetime
df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)

# Extract date
df["date"] = df["timestamp"].dt.date

# Daily Event Analysis
daily_events = df.groupby("date")["event_type"].value_counts().unstack(fill_value=0)

# Create Daily Advertising Events Chart
daily_events[["impression", "click", "conversion"]].plot(
    kind="line",
    marker="o",
    figsize=(10, 5)
)

plt.title("Daily Advertising Events Analysis")
plt.xlabel("Date")
plt.ylabel("Number of Events")
plt.legend(["Impressions", "Clicks", "Conversions"])
plt.grid(True)
plt.tight_layout()

# Display Chart
plt.show()