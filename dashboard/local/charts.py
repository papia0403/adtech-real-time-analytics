#______________________________Plotly charts for the local AdTech dashboard____________________________

import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

from data_loader import display_name

# Each advertiser keeps one color in every chart.
ADVERTISER_COLORS = {
    "ADV001": "#2563eb",
    "ADV002": "#e07b1f",
    "ADV003": "#0f9f8f",
}
OTHER_COLOR = "#64748b"

# Each measure also keeps one color in every chart.
IMPRESSIONS_COLOR = "#a9b8d4"
CTR_COLOR = "#6d4bd8"
CONVERSION_RATE_COLOR = "#d6477f"

FUNNEL_COLORS = ["#14213d", "#3b5a94", "#7f9fd1"]
HEATMAP_COLORS = ["#eef4fc", "#c3d7f3", "#8db2e6", "#4d82cc", "#1f4e96"]
GRID = "#e9edf5"


def _style(figure: go.Figure, height: int, legend: bool = False) -> go.Figure:
      #Apply the look shared by every chart.
    figure.update_layout(
        height=height,
        margin=dict(l=0, r=0, t=28 if legend else 8, b=0),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        showlegend=legend,
        legend=dict(orientation="h", x=0, y=1.02, yanchor="bottom", title=None),
        dragmode=False,
    )
    figure.update_xaxes(showgrid=False, zeroline=False)
    figure.update_yaxes(gridcolor=GRID, zeroline=False)
    return figure


def _day_labels(dates: pd.Series) -> pd.Series:
    #Turn dates into short labels such as 21 Dec
    return dates.map("{:%d %b}".format)


def _bar_width(bars: int) -> float:
    #Return the bar width, kept slim when filters leave only a few bars.
    return 0.55 * min(bars / 6, 1)


def advertiser_color(advertiser_id: str) -> str:
    return ADVERTISER_COLORS.get(advertiser_id, OTHER_COLOR)


def traffic_chart(daily: pd.DataFrame) -> go.Figure:
    #Daily impressions (columns) above daily CTR (line)
    days = _day_labels(daily["event_date"])
    figure = make_subplots(
        rows=2, cols=1, shared_xaxes=True, row_heights=[0.6, 0.4], vertical_spacing=0.1
    )
    figure.add_bar(
        name="Impressions",
        x=days,
        y=daily["impressions"],
        width=_bar_width(len(days)),
        marker=dict(color=IMPRESSIONS_COLOR, cornerradius=4),
        hovertemplate="%{x}<br>Impressions: %{y:,.0f}<extra></extra>",
        row=1,
        col=1,
    )
    figure.add_scatter(
        name="CTR",
        x=days,
        y=daily["ctr_pct"],
        mode="lines+markers+text",
        texttemplate="%{y:.1f}%",
        textposition="top center",
        line=dict(color=CTR_COLOR, width=2.5),
        marker=dict(size=8),
        hovertemplate="%{x}<br>CTR: %{y:.2f}%<extra></extra>",
        row=2,
        col=1,
    )
    _style(figure, height=330, legend=True)
    figure.update_xaxes(type="category")
    figure.update_yaxes(tickformat=",", nticks=5, row=1, col=1)
    highest = daily["ctr_pct"].max()
    figure.update_yaxes(
        range=[0, (highest if highest > 0 else 1) * 1.5],
        ticksuffix="%",
        nticks=4,
        row=2,
        col=1,
    )
    return figure


def funnel_chart(kpis: dict) -> go.Figure:
    #Drop-off from impressions to clicks to conversions.
    stages = ["Impressions", "Clicks", "Conversions"]
    values = [kpis["impressions"], kpis["clicks"], kpis["conversions"]]
    figure = go.Figure(
        go.Funnel(
            y=stages,
            x=values,
            texttemplate="<b>%{value:,}</b>",
            textposition="auto",
            marker=dict(color=FUNNEL_COLORS),
            connector=dict(fillcolor="#eef2f9", line=dict(width=0)),
            hovertemplate=(
                "%{y}: %{value:,}<br>%{percentInitial:.1%} of impressions<extra></extra>"
            ),
        )
    )
    _style(figure, height=330)
    figure.update_yaxes(showgrid=False)
    return figure


def advertiser_chart(by_day: pd.DataFrame) -> go.Figure:
    #Daily conversions, stacked by advertiser.
    days = _day_labels(by_day["event_date"].drop_duplicates().sort_values())
    figure = go.Figure()
    for advertiser_id, rows in by_day.groupby("advertiser_id"):
        figure.add_bar(
            name=display_name(advertiser_id),
            x=_day_labels(rows["event_date"]),
            y=rows["conversions"],
            width=_bar_width(len(days)),
            marker=dict(
                color=advertiser_color(advertiser_id), line=dict(color="white", width=1.5)
            ),
            hovertemplate="%{x}<br>%{fullData.name}: %{y:,}<extra></extra>",
        )
    _style(figure, height=300, legend=True)
    figure.update_layout(barmode="stack", legend_traceorder="normal")
    figure.update_xaxes(
        type="category", categoryorder="array", categoryarray=days.tolist()
    )
    return figure


def publisher_chart(by_publisher: pd.DataFrame) -> go.Figure:
    #CTR and conversion rate side by side for each publisher
    figure = go.Figure()
    for name, column, color in [
        ("CTR", "ctr_pct", CTR_COLOR),
        ("Conversion rate", "conversion_rate_pct", CONVERSION_RATE_COLOR),
    ]:
        figure.add_bar(
            name=name,
            x=by_publisher["publisher_id"].map(display_name),
            y=by_publisher[column],
            marker=dict(color=color, cornerradius=4),
            texttemplate="%{y:.1f}%",
            textposition="outside",
            constraintext="none",
            textangle=0,
            cliponaxis=False,
            hovertemplate="%{x}<br>%{fullData.name}: %{y:.2f}%<extra></extra>",
        )
    _style(figure, height=300, legend=True)
    figure.update_layout(barmode="group", bargap=0.45, bargroupgap=0.12)
    figure.update_yaxes(ticksuffix="%", nticks=5)
    return figure


def campaign_chart(by_campaign: pd.DataFrame) -> go.Figure:
    #Top 10 campaigns by conversions, colored by advertiser
    ranked = by_campaign.head(10)
    figure = go.Figure()
    for advertiser_id, rows in ranked.groupby("advertiser_id"):
        figure.add_bar(
            name=display_name(advertiser_id),
            x=rows["conversions"],
            y=rows["campaign_id"].map(display_name),
            orientation="h",
            width=_bar_width(len(ranked)),
            marker=dict(color=advertiser_color(advertiser_id), cornerradius=4),
            texttemplate="%{x:,}",
            textposition="outside",
            cliponaxis=False,
            hovertemplate=(
                "%{y} (%{fullData.name})<br>Conversions: %{x:,}<extra></extra>"
            ),
        )
    _style(figure, height=320, legend=True)
    order = ranked["campaign_id"].map(display_name).tolist()
    figure.update_xaxes(visible=False)
    figure.update_yaxes(
        categoryorder="array",
        categoryarray=order[::-1],
        showgrid=False,
        ticksuffix="  ",
    )
    return figure


def efficiency_chart(by_campaign: pd.DataFrame) -> go.Figure:
    #CTR against conversion rate, one point per campaign
    points = by_campaign.dropna(subset=["ctr_pct", "conversion_rate_pct"])
    points = points.sort_values("ctr_pct").reset_index(drop=True)
    # Labels go left for the lower half and right for the upper half,
    # so campaigns with similar results do not overlap.
    points["side"] = [
        "middle left" if position < len(points) / 2 else "middle right"
        for position in points.index
    ]
    figure = go.Figure()
    for advertiser_id, rows in points.groupby("advertiser_id"):
        figure.add_scatter(
            name=display_name(advertiser_id),
            x=rows["ctr_pct"],
            y=rows["conversion_rate_pct"],
            mode="markers+text",
            text="  " + rows["campaign_id"].map(display_name) + "  ",
            textposition=rows["side"],
            marker=dict(
                size=16,
                color=advertiser_color(advertiser_id),
                line=dict(color="white", width=2),
            ),
            hovertemplate=(
                "%{text}<br>CTR: %{x:.2f}%<br>"
                "Conversion rate: %{y:.2f}%<extra></extra>"
            ),
        )
    _style(figure, height=320, legend=True)
    if len(points):
        low, high = points["ctr_pct"].min(), points["ctr_pct"].max()
        space = max((high - low) * 0.45, 1)
        figure.update_xaxes(range=[low - space, high + space])
    figure.update_xaxes(title="CTR", ticksuffix="%", showgrid=True, gridcolor=GRID)
    figure.update_yaxes(title="Conversion rate", ticksuffix="%", nticks=6)
    return figure


def activity_chart(by_hour: pd.DataFrame) -> go.Figure:
    #Heatmap of all events by day and hour
    events = by_hour["impressions"] + by_hour["clicks"] + by_hour["conversions"]
    grid = (
        by_hour.assign(events=events)
        .pivot(index="event_date", columns="event_hour", values="events")
        .reindex(columns=range(24))
        .sort_index(ascending=False)
    )
    figure = go.Figure(
        go.Heatmap(
            z=grid.to_numpy(dtype=float),
            x=[f"{hour:02d}:00" for hour in grid.columns],
            y=[f"{day:%d %b}" for day in grid.index],
            colorscale=HEATMAP_COLORS,
            # Ignore a few unusually quiet hours so the other shades stay distinct.
            zmin=events.quantile(0.03),
            zmax=events.max(),
            xgap=2,
            ygap=2,
            colorbar=dict(title="Events", thickness=10, outlinewidth=0),
            hoverongaps=False,
            hovertemplate="%{y}, %{x}<br>Events: %{z:,.0f}<extra></extra>",
        )
    )
    _style(figure, height=290)
    figure.update_xaxes(type="category", tickangle=0, dtick=2)
    figure.update_yaxes(type="category", showgrid=False, ticksuffix="  ")
    return figure