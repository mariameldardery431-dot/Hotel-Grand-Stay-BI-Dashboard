
import pandas as pd
import plotly.express as px

# Load prepared data
data = pd.read_csv("data/hotel_reservations_cleaned.csv")

# Chart 1: Monthly Bookings
monthly_data = (
    data.groupby("arrival_month")
    .size()
    .reset_index(name="bookings")
)

fig1 = px.bar(
    monthly_data,
    x="arrival_month",
    y="bookings",
    title="Monthly Hotel Bookings",
    labels={
        "arrival_month": "Arrival Month",
        "bookings": "Number of Bookings"
    }
)

fig1.show()


# Chart 2: Booking Status
status_data = data["booking_status"].value_counts().reset_index()
status_data.columns = ["booking_status", "count"]

fig2 = px.pie(
    status_data,
    names="booking_status",
    values="count",
    title="Booking Status Distribution"
)

fig2.show()


# Chart 3: Room Type Performance
room_data = (
    data.groupby("room_type_reserved")
    .size()
    .reset_index(name="bookings")
)

fig3 = px.bar(
    room_data,
    x="room_type_reserved",
    y="bookings",
    title="Bookings by Room Type",
    labels={
        "room_type_reserved": "Room Type",
        "bookings": "Number of Bookings"
    }
)

fig3.show()

