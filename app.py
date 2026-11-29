

import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# 1. Page Configuration
st.set_page_config(
    page_title="Hotel Business Intelligence Dashboard",
    layout="wide"
)


# Custom Dashboard Styling
st.markdown("""
<style>

/* Main Background */
.stApp {
    background-color: #F7F4EE;
}

/* Sidebar Styling */
[data-testid="stSidebar"] {
    background-color: #142F4B;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

/* Dashboard Titles */
h1, h2, h3 {
    color: #142F4B;
    font-weight: 700;
}

/* KPI Cards */
[data-testid="stMetric"] {
    background-color: white;
    border: 1px solid #E5D5B8;
    border-left: 4px solid #C49A5A;
    padding: 18px;
    border-radius: 12px;
    box-shadow: 0 3px 10px rgba(20, 47, 75, 0.08);
}

/* KPI Labels */
[data-testid="stMetricLabel"] {
    color: #142F4B !important;
}

/* Buttons */
.stDownloadButton button {
    background-color: #C49A5A;
    color: #142F4B;
    border: none;
    border-radius: 8px;
    font-weight: bold;
    padding: 10px 20px;
}

.stDownloadButton button:hover {
    background-color: #D8B77E;
    color: #142F4B;
}

/* Divider */
hr {
    border-color: #D8C39E;
}



/* Professional Section Headers */
.section-header {
    background: #142F4B;
    color: #FFFFFF;
    padding: 13px 18px;
    border-left: 5px solid #C49A5A;
    border-radius: 8px;
    font-size: 18px;
    font-weight: 700;
    margin: 18px 0 14px 0;
    letter-spacing: 0.3px;
}

/* Chart Headers */
.chart-header {
    background: #142F4B;
    color: #FFFFFF;
    padding: 11px 14px;
    border-left: 4px solid #C49A5A;
    border-radius: 8px 8px 0 0;
    font-size: 15px;
    font-weight: 600;
    margin-bottom: 0;
}

/* Chart Containers */
[data-testid="stPlotlyChart"] {
    background: #FFFFFF;
    border: 1px solid #E5D5B8;
    border-radius: 0 0 10px 10px;
    padding: 8px;
}

</style>
""", unsafe_allow_html=True)


# 2. Load Cleaned Dataset
@st.cache_data
def load_data():
    file_path = Path(__file__).parent / "data" / "hotel_reservations_cleaned.csv"
    return pd.read_csv(file_path)

data = load_data()

# 3. Dashboard Title


# Hotel Branding Header
header_col1, header_col2, header_col3 = st.columns([1, 3, 3])

with header_col1:
    st.image("assets/hotel_logo.svg", width=100)

with header_col2:
    st.markdown(
        """
        <h1 style="color:#142F4B; margin-bottom:0;">
            Hotel Grand Stay
        </h1>
        <h3 style="color:#142F4B; margin-top:0;">
            Hotel Business Intelligence Dashboard
        </h3>
        <p style="color:#555;">
            Analyze hotel bookings, cancellations, and room performance.
        </p>
        """,
        unsafe_allow_html=True
    )

with header_col3:
    st.image("assets/hotel_room.png", width=320)

# 4. Sidebar Filters
st.sidebar.header("Dashboard Filters")

months = sorted(data["arrival_month"].dropna().unique().tolist())
rooms = sorted(data["room_type_reserved"].dropna().unique().tolist())
channels = sorted(data["market_segment_type"].dropna().unique().tolist())

selected_months = st.sidebar.multiselect(
    "Select Arrival Month",
    options=months,
    default=months
)

selected_rooms = st.sidebar.multiselect(
    "Select Room Type",
    options=rooms,
    default=rooms
)

selected_channels = st.sidebar.multiselect(
    "Select Booking Channel",
    options=channels,
    default=channels
)

# 5. Apply Filters
filtered_data = data[
    (data["arrival_month"].isin(selected_months)) &
    (data["room_type_reserved"].isin(selected_rooms)) &
    (data["market_segment_type"].isin(selected_channels))
]

# 6. Handle Empty Results
if filtered_data.empty:
    st.warning("No bookings found. Please change your filters.")
    st.stop()





st.markdown(
    f"""
    <div style="
        background-color: #142F4B;
        border-left: 5px solid #C49A5A;
        border-radius: 8px;
        padding: 15px 20px;
        margin: 15px 0;
        color: #F7F4EE;
        font-size: 17px;
        font-weight: bold;
    ">
        BOOKINGS MATCHING YOUR FILTERS
        &nbsp;&nbsp; | &nbsp;&nbsp;
        <span style="color: #E2BC7A;">
            {len(filtered_data):,}
        </span>
    </div>
    """,
    unsafe_allow_html=True
)

# 7. Calculate KPIs

total_bookings = len(filtered_data)

canceled_bookings = (
    filtered_data["booking_status"] == "Canceled"
).sum()

cancellation_rate = (
    canceled_bookings / total_bookings
) * 100

average_price = filtered_data.loc[
    filtered_data["avg_price_per_room"] > 0,
    "avg_price_per_room"
].mean()

average_nights = filtered_data["total_nights"].mean()

# Overall dataset benchmarks
overall_cancellation_rate = (
    (data["booking_status"] == "Canceled").mean() * 100
)

overall_average_price = data.loc[
    data["avg_price_per_room"] > 0,
    "avg_price_per_room"
].mean()

overall_average_nights = data["total_nights"].mean()

# 8. Display KPI Cards

st.divider()
st.markdown(
    '<div class="section-header">Key Performance Indicators</div>',
    unsafe_allow_html=True
)
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Bookings",
        f"{total_bookings:,}",
        delta=f"{total_bookings / len(data) * 100:.1f}% of all bookings",
        delta_color="off"
    )

with col2:
    st.metric(
        "Canceled Bookings",
        f"{canceled_bookings:,}"
    )

with col3:
    st.metric(
        "Cancellation Rate",
        f"{cancellation_rate:.2f}%",
        delta=f"{cancellation_rate - overall_cancellation_rate:+.2f} percentage points",
        delta_color="inverse"
    )

with col4:
    st.metric(
        "Average Room Price",
        f"{average_price:.2f}" if pd.notna(average_price) else "N/A",
        delta=f"{average_price - overall_average_price:+.2f} vs overall"
        if pd.notna(average_price) else None
    )

st.caption(
    f"Average stay length: {average_nights:.2f} nights"
    if pd.notna(average_nights) else "Average stay length: N/A"
)


# 9. Interactive Visualizations

st.divider()
st.markdown(
    '<div class="section-header">Hotel Booking Analysis</div>',
    unsafe_allow_html=True
)
# Chart 1: Monthly Booking Trend
monthly_data = (
    filtered_data.groupby("arrival_month")
    .size()
    .reset_index(name="bookings")
    .sort_values("arrival_month")
)

fig1 = px.line(
    monthly_data,
    x="arrival_month",
    y="bookings",
    markers=True,
    title="Monthly Booking Trend",
    labels={
        "arrival_month": "Arrival Month",
        "bookings": "Number of Bookings"
    }
)



# Chart 2: Booking Status Distribution
status_data = (
    filtered_data["booking_status"]
    .value_counts()
    .reset_index()
)

status_data.columns = ["booking_status", "count"]

fig2 = px.pie(
    status_data,
    names="booking_status",
    values="count",
    title="Booking Status Distribution",
    hole=0.4
)



# Chart 3: Cancellation Rate by Booking Channel
channel_data = (
    filtered_data.groupby("market_segment_type")
    .agg(
        total_bookings=("booking_status", "size"),
        canceled_bookings=(
            "booking_status",
            lambda x: (x == "Canceled").sum()
        )
    )
    .reset_index()
)

channel_data["cancellation_rate"] = (
    channel_data["canceled_bookings"] /
    channel_data["total_bookings"] * 100
)

fig3 = px.bar(
    channel_data,
    x="market_segment_type",
    y="cancellation_rate",
    text_auto=".1f",
    title="Cancellation Rate by Booking Channel",
    labels={
        "market_segment_type": "Booking Channel",
        "cancellation_rate": "Cancellation Rate (%)"
    }
)


# Apply Navy and Gold Colors to Charts

fig1.update_layout(template="plotly_white")
fig1.update_traces(
    line=dict(color="#C49A5A", width=3),
    marker=dict(color="#142F4B", size=8)
)

fig2.update_layout(template="plotly_white")
fig2.update_traces(
    marker=dict(colors=["#142F4B", "#C49A5A"])
)

fig3.update_layout(template="plotly_white")
fig3.update_traces(
    marker_color="#C49A5A"
)



# Display Charts in Columns

chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.plotly_chart(
        fig1,
        use_container_width=True,
        config={"displayModeBar": False}
    )

with chart_col2:
    st.plotly_chart(
        fig2,
        use_container_width=True,
        config={"displayModeBar": False}
    )

st.plotly_chart(
    fig3,
    use_container_width=True,
    config={"displayModeBar": False}
)


# 10. Automated Business Insights

st.divider()
st.markdown(
    '<div class="section-header">Business Insights</div>',
    unsafe_allow_html=True
)
# Find the month with the highest bookings
best_month = monthly_data.loc[
    monthly_data["bookings"].idxmax()
]

# Find the booking channel with the highest cancellation rate
highest_cancel_channel = channel_data.loc[
    channel_data["cancellation_rate"].idxmax()
]

st.info(
    f"""
    **Booking Insight:** Month {int(best_month['arrival_month'])}
    has the highest number of bookings ({int(best_month['bookings']):,}).

    **Cancellation Insight:** The {highest_cancel_channel['market_segment_type']}
    channel has the highest cancellation rate
    ({highest_cancel_channel['cancellation_rate']:.2f}%).
    """
)


# 11. Download Filtered Data

st.divider()
st.markdown(
    '<div class="section-header">Download Filtered Data</div>',
    unsafe_allow_html=True
)
csv_data = filtered_data.to_csv(
    index=False
).encode("utf-8-sig")

st.download_button(
    label="Download Filtered Bookings CSV",
    data=csv_data,
    file_name="filtered_hotel_bookings.csv",
    mime="text/csv"
)



