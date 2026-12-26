#___________________________AdTech Analytics: local Streamlit dashboard_________________________________

#Run from the project root: streamlit run dashboard/local/app.py

from pathlib import Path

import pandas as pd
import streamlit as st

import charts
import metrics
from data_loader import display_name, load_events

st.set_page_config(page_title="AdTech Analytics", page_icon="📊", layout="wide")

st.html(Path(__file__).with_name("style.css"))

VERSION = "Version 3"
PLOTLY_CONFIG = {"displayModeBar": False}

COLUMN_LABELS = {
    "event_date": st.column_config.DateColumn("Date", format="DD MMM YYYY"),
    "event_hour": st.column_config.NumberColumn("Hour", format="%02d:00"),
    "advertiser_id": "Advertiser ID",
    "campaign_id": "Campaign ID",
    "publisher_id": "Publisher ID",
    "name": "Name",
    "campaigns": "Campaigns",
    "impressions": st.column_config.NumberColumn("Impressions", format="localized"),
    "clicks": st.column_config.NumberColumn("Clicks", format="localized"),
    "conversions": st.column_config.NumberColumn("Conversions", format="localized"),
    "ctr_pct": st.column_config.NumberColumn("CTR", format="%.2f%%"),
    "conversion_rate_pct": st.column_config.NumberColumn(
        "Conversion rate", format="%.2f%%"
    ),
}


@st.cache_data(ttl=300, show_spinner="Loading events from PostgreSQL...")
def get_events() -> pd.DataFrame:
    """Load events, keeping them in memory for five minutes."""
    return load_events()


def percent(value) -> str:
    return "n/a" if value is None else f"{value:.2f}%"


def share(part: int, whole: int) -> str:
    return f"{100 * part / whole:.1f}% of events"


def show_table(table: pd.DataFrame, id_column: str | None = None) -> None:
    if id_column:
        table = table.copy()
        position = table.columns.get_loc(id_column) + 1
        table.insert(position, "name", table[id_column].map(display_name))
    st.dataframe(table, hide_index=True, column_config=COLUMN_LABELS)


def show_chart(name: str, title: str, note: str, figure) -> None:
    with st.container(key=f"card-{name}"):
        st.subheader(title, anchor=False)
        st.caption(note)
        st.plotly_chart(figure, config=PLOTLY_CONFIG, key=f"chart-{name}")


def leader_note(summary: pd.DataFrame, id_column: str) -> str:
    #Name the row with the most conversions
    best = summary.loc[summary["conversions"].idxmax()]
    if best["conversions"] == 0:
        return "No conversions for these filters"
    return f"{display_name(best[id_column])} leads with {best['conversions']:,} conversions"


def leaders(summary: pd.DataFrame, id_column: str) -> pd.DataFrame:
    #Return the top item for each event type, including ties (Q6, Q7)
    rows = []
    for column in ["impressions", "clicks", "conversions"]:
        best = summary[column].max()
        winners = summary.loc[summary[column] == best, id_column]
        rows.append(
            {
                "Metric": column.capitalize(),
                "Leader": ", ".join(winners.map(display_name)),
                "Total": best,
            }
        )
    return pd.DataFrame(rows)


# ---------- Header ----------
with st.container(key="header"):
    title_area, refresh_area = st.columns([6, 1], vertical_alignment="center")
    title_area.title("AdTech Campaign Performance", anchor=False)
    subtitle = title_area.empty()
    if refresh_area.button("Refresh", icon=":material/refresh:", width="stretch"):
        get_events.clear()

try:
    events = get_events()
except Exception as error:
    st.error("Could not load data from PostgreSQL.")
    st.code(str(error), language=None)
    st.info("Check that PostgreSQL is running and that the DB settings in .env are right.")
    st.stop()

if events.empty:
    st.warning("The ad_events table is empty. Run src/local/import_data_to_postgres.py first.")
    st.stop()

local_time = events["event_timestamp"].dt.tz_convert(metrics.REPORT_TIMEZONE)
first_event, last_event = local_time.min(), local_time.max()
subtitle.markdown(
    f"{first_event:%d %b %Y %H:%M} to {last_event:%d %b %Y %H:%M} "
    f"({metrics.REPORT_TIMEZONE}). First and last days may be partial. {VERSION}"
)

# ---------- Filters ----------
filters = st.container(key="card-filters")
date_area, advertiser_area, campaign_area, publisher_area = filters.columns(4)

dates = date_area.date_input(
    "Date range",
    value=(first_event.date(), last_event.date()),
    min_value=first_event.date(),
    max_value=last_event.date(),
    format="DD/MM/YYYY",
)
advertisers = advertiser_area.multiselect(
    "Advertiser",
    sorted(events["advertiser_id"].unique()),
    format_func=display_name,
    placeholder="All advertisers",
)
available = events
if advertisers:
    available = events[events["advertiser_id"].isin(advertisers)]
campaigns = campaign_area.multiselect(
    "Campaign",
    sorted(available["campaign_id"].unique()),
    format_func=display_name,
    placeholder="All campaigns",
)
publishers = publisher_area.multiselect(
    "Publisher",
    sorted(events["publisher_id"].unique()),
    format_func=display_name,
    placeholder="All publishers",
)

if len(dates) != 2:
    st.info("Select an end date to continue.")
    st.stop()

selected = local_time.dt.date.between(dates[0], dates[1])
if advertisers:
    selected &= events["advertiser_id"].isin(advertisers)
if campaigns:
    selected &= events["campaign_id"].isin(campaigns)
if publishers:
    selected &= events["publisher_id"].isin(publishers)
filtered = events[selected].assign(
    event_date=local_time.dt.date, event_hour=local_time.dt.hour
)

if filtered.empty:
    st.info("No events match these filters.")
    st.stop()

# ---------- Summaries ----------
kpis = metrics.overall_kpis(filtered)
daily = metrics.daily_performance(filtered)
hourly = metrics.hourly_performance(filtered)
by_campaign = metrics.campaign_performance(filtered)
by_publisher = metrics.publisher_performance(filtered)
by_advertiser = metrics.advertiser_performance(filtered)
advertiser_by_day = metrics.summarize_by(filtered, ["event_date", "advertiser_id"])
activity = metrics.summarize_by(filtered, ["event_date", "event_hour"])

# ---------- KPIs ----------
total = kpis["total_events"]
cards = [
    ("Total events", f"{total:,}", "All event types"),
    ("Impressions", f"{kpis['impressions']:,}", share(kpis["impressions"], total)),
    ("Clicks", f"{kpis['clicks']:,}", share(kpis["clicks"], total)),
    ("Conversions", f"{kpis['conversions']:,}", share(kpis["conversions"], total)),
    ("CTR", percent(kpis["ctr_pct"]), "Clicks ÷ impressions"),
    ("Conversion rate", percent(kpis["conversion_rate_pct"]), "Conversions ÷ clicks"),
]
for position, (area, card) in enumerate(zip(st.columns(len(cards)), cards)):
    label, value, note = card
    with area.container(key=f"kpi-{position}"):
        st.metric(label, value)
        st.caption(note)

# ---------- Charts ----------
left, right = st.columns([2, 1])
with left:
    show_chart(
        "traffic",
        "Daily impressions and CTR",
        "How much traffic the ads received, and how often people clicked",
        charts.traffic_chart(daily),
    )
with right:
    show_chart(
        "funnel",
        "Conversion funnel",
        f"CTR {percent(kpis['ctr_pct'])}, then "
        f"{percent(kpis['conversion_rate_pct'])} of clicks convert",
        charts.funnel_chart(kpis),
    )

left, right = st.columns([2, 1])
with left:
    show_chart(
        "advertiser",
        "Daily conversions by advertiser",
        leader_note(by_advertiser, "advertiser_id"),
        charts.advertiser_chart(advertiser_by_day),
    )
with right:
    show_chart(
        "publisher",
        "Publisher efficiency",
        "CTR and click-to-conversion rate",
        charts.publisher_chart(by_publisher),
    )

left, right = st.columns(2)
with left:
    show_chart(
        "campaign",
        "Top campaigns by conversions",
        leader_note(by_campaign, "campaign_id"),
        charts.campaign_chart(by_campaign),
    )
with right:
    show_chart(
        "efficiency",
        "Campaign efficiency",
        "Further right gets more clicks, higher up converts more of them",
        charts.efficiency_chart(by_campaign),
    )

show_chart(
    "activity",
    f"Activity by day and hour ({metrics.REPORT_TIMEZONE})",
    "All events. Darker cells are busier hours, blank cells have no events",
    charts.activity_chart(activity),
)

# ---------- Tables ----------
with st.container(key="card-details"):
    st.subheader("Details", anchor=False)
    tabs = st.tabs(
        ["Top performers", "Campaigns", "Advertisers", "Publishers", "Daily", "Hourly"]
    )
    with tabs[0]:
        left, middle, right = st.columns(3)
        with left:
            st.markdown("**Leading campaigns**")
            st.dataframe(leaders(by_campaign, "campaign_id"), hide_index=True)
        with middle:
            st.markdown("**Leading publishers**")
            st.dataframe(leaders(by_publisher, "publisher_id"), hide_index=True)
        with right:
            st.markdown("**Best campaign per advertiser**")
            best = by_campaign.groupby("advertiser_id")["conversions"].transform("max")
            winners = by_campaign[by_campaign["conversions"] == best]
            winners = winners.sort_values("advertiser_id")
            st.dataframe(
                pd.DataFrame(
                    {
                        "Advertiser": winners["advertiser_id"].map(display_name),
                        "Campaign": winners["campaign_id"].map(display_name),
                        "Conversions": winners["conversions"],
                    }
                ),
                hide_index=True,
            )
    with tabs[1]:
        show_table(by_campaign, "campaign_id")
    with tabs[2]:
        show_table(by_advertiser, "advertiser_id")
    with tabs[3]:
        show_table(by_publisher, "publisher_id")
    with tabs[4]:
        show_table(daily)
    with tabs[5]:
        show_table(hourly)