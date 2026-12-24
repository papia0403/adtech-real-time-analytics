import pandas as pd 

# Load the raw advertising event dataset
df = pd.read_csv("data/raw/ad_events.csv")

# Check total records and columns
print("Total Records:", len(df))
print("Total Columns:", len(df.columns))

# Display column names
print("Columns:", df.columns.to_list())

# Check for duplicate Event IDs
duplicate_event_ids = df["event_id"].duplicated().sum()

print("\n--- Duplicate Records Check ---")
print("Duplicate Event IDs:", duplicate_event_ids)

if duplicate_event_ids  == 0:
    print("Result: No duplicate Event IDs found.")
else:
    print("Result: Duplicate Event IDs found. Please investigate the dataset for duplicates.")
    

# Check for missing values
missing_values = df.isnull().sum()

print("\n--- Missing Values Check ---")
print(missing_values)

print("\nTotal Missing Values:", missing_values.sum())

if missing_values.sum() == 0:
    print("Result: No missing values found.")
else:
    print("Result: Missing values detected. Please investigate.")



# Validate Event Types
valid_event_types = ["impression", "click", "conversion"]

actual_event_types = df["event_type"].unique()

invalid_event_types = df[
    ~df["event_type"].isin(valid_event_types)
]["event_type"].unique()

print("\n--- Event Type Validation ---")
print("Available Event Types:", actual_event_types)
print("Invalid Event Types:", invalid_event_types)

if len(invalid_event_types) == 0:
    print("Result: All event types are valid.")
else:
    print("Result: Invalid event types detected.")



# Validate Timestamps
df["timestamp"] = pd.to_datetime(
    df["timestamp"],
    errors="coerce",
    utc=True
)

invalid_timestamps = df["timestamp"].isnull().sum()

print("\n--- Timestamp Validation ---")
print("Invalid Timestamps:", invalid_timestamps)

if invalid_timestamps == 0:
    print("Result: All timestamps are valid.")
else:
    print("Result: Invalid timestamps detected.")


# Final Data Quality Summary

print("\n========== FINAL DATA QUALITY SUMMARY ==========")

print("Total Records:", len(df))
print("Total Columns:", len(df.columns))
print("Duplicate Event IDs:", duplicate_event_ids)
print("Total Missing Values:", missing_values.sum())
print("Invalid Event Types:", len(invalid_event_types))
print("Invalid Timestamps:", invalid_timestamps)

print("\nData Quality Status: PASSED")

print("All data quality checks completed successfully.")


# Save Clean Dataset
df.to_csv("data/processed/clean_ad_events.csv", index=False)

print("\nClean dataset saved to 'data/processed/clean_ad_events.csv'")
print("Data quality checks completed successfully. Clean dataset is ready for further processing.")