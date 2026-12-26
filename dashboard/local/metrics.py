#________________________Metric calculations for the local AdTech dashboard.________________________________

#Every function takes a DataFrame of ad events and returns a result.
#This file does not connect to the database or draw anything on screen.

from pathlib import Path

import pandas as pd

# Time zone used to group events into days and hours.
# Use "Asia/Kolkata" to report in Indian time instead.
REPORT_TIMEZONE = "UTC"

EVENT_COLUMNS = {
    "impression": "impressions",
    "click": "clicks",
    "conversion": "conversions",
}


def _percentage(part: pd.Series, whole: pd.Series) -> pd.Series:
    """Return part / whole as a percentage, left empty where whole is zero."""
    return (100 * part / whole.where(whole > 0)).round(2)


def summarize_by(events: pd.DataFrame, group) -> pd.DataFrame:
    #Count events per group and add CTR and conversion rate.

    # group is a column name, a list of column names, or a Series.
    
    summary = (
        events.groupby([events["event_type"], *_as_list(events, group)])
        .size()
        .unstack("event_type", fill_value=0)
        .reindex(columns=list(EVENT_COLUMNS), fill_value=0)
        .rename(columns=EVENT_COLUMNS)
        .rename_axis(columns=None)
        .reset_index()
    )
    summary["ctr_pct"] = _percentage(summary["clicks"], summary["impressions"])
    summary["conversion_rate_pct"] = _percentage(
        summary["conversions"], summary["clicks"]
    )
    return summary


def _as_list(events: pd.DataFrame, group) -> list:
    #Turn the `group` argument into a list of Series to group by.
    if isinstance(group, pd.Series):
        return [group]
    if isinstance(group, str):
        group = [group]
    return [events[column] for column in group]


def overall_kpis(events: pd.DataFrame) -> dict:
    #Return the headline numbers (Q1 and Q5 in analytics_queries.sql).
    counts = events["event_type"].value_counts()
    impressions = int(counts.get("impression", 0))
    clicks = int(counts.get("click", 0))
    conversions = int(counts.get("conversion", 0))
    return {
        "total_events": len(events),
        "impressions": impressions,
        "clicks": clicks,
        "conversions": conversions,
        "ctr_pct": round(100 * clicks / impressions, 2) if impressions else None,
        "conversion_rate_pct": (
            round(100 * conversions / clicks, 2) if clicks else None
        ),
    }


def daily_performance(events: pd.DataFrame) -> pd.DataFrame:
    #Return one row per day (Q8)
    local_time = events["event_timestamp"].dt.tz_convert(REPORT_TIMEZONE)
    return summarize_by(events, local_time.dt.date.rename("event_date"))


def hourly_performance(events: pd.DataFrame) -> pd.DataFrame:
    #Return one row per hour of the day, 0 to 23 (Q9).
    local_time = events["event_timestamp"].dt.tz_convert(REPORT_TIMEZONE)
    return summarize_by(events, local_time.dt.hour.rename("event_hour"))


def campaign_performance(events: pd.DataFrame) -> pd.DataFrame:
    #Return one row per campaign, most conversions first (Q4, Q6, Q12).
    summary = summarize_by(events, ["advertiser_id", "campaign_id"])
    return summary.sort_values(
        ["conversions", "campaign_id"], ascending=[False, True], ignore_index=True
    )


def publisher_performance(events: pd.DataFrame) -> pd.DataFrame:
    #Return one row per publisher, most conversions first (Q7, Q10).
    summary = summarize_by(events, "publisher_id")
    return summary.sort_values(
        ["conversions", "publisher_id"], ascending=[False, True], ignore_index=True
    )


def advertiser_performance(events: pd.DataFrame) -> pd.DataFrame:
    #Return one row per advertiser, highest CTR first (Q3, Q11).
    summary = summarize_by(events, "advertiser_id")
    campaigns = events.groupby("advertiser_id")["campaign_id"].nunique()
    summary.insert(1, "campaigns", summary["advertiser_id"].map(campaigns))
    return summary.sort_values(
        ["ctr_pct", "advertiser_id"], ascending=[False, True], ignore_index=True
    )


if __name__ == "__main__":
    # Quick check using the processed CSV. It only reads the file.
    project_root = Path(__file__).resolve().parents[2]
    sample = pd.read_csv(project_root / "data" / "processed" / "clean_ad_events.csv")
    # The CSV calls this column "timestamp"; the database uses "event_timestamp".
    sample = sample.rename(columns={"timestamp": "event_timestamp"})
    sample["event_timestamp"] = pd.to_datetime(sample["event_timestamp"], utc=True)

    print("OVERALL KPIS")
    for name, value in overall_kpis(sample).items():
        print(f"  {name}: {value}")

    for title, table in {
        "ADVERTISERS": advertiser_performance(sample),
        "CAMPAIGNS": campaign_performance(sample),
        "PUBLISHERS": publisher_performance(sample),
        "DAILY": daily_performance(sample),
        "HOURLY": hourly_performance(sample),
    }.items():
        print(f"\n{title}")
        print(table.to_string(index=False))