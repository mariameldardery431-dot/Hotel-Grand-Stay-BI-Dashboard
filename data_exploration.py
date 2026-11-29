
import pandas as pd

# Load prepared dataset
data = pd.read_csv("data/hotel_reservations_cleaned.csv")

# 1. Total bookings
total_bookings = len(data)

# 2. Canceled bookings
canceled_bookings = (
    data["booking_status"] == "Canceled"
).sum()

# 3. Cancellation rate
cancellation_rate = (
    canceled_bookings / total_bookings
) * 100

# 4. Average room price (excluding zero prices)
average_price = data.loc[
    data["avg_price_per_room"] > 0,
    "avg_price_per_room"
].mean()

# 5. Most reserved room type
most_reserved_room = (
    data["room_type_reserved"].value_counts().idxmax()
)

# 6. Most common booking channel
most_common_channel = (
    data["market_segment_type"].value_counts().idxmax()
)

# Display results
print("===== HOTEL BUSINESS OVERVIEW =====")

print("Total Bookings:", total_bookings)

print("Canceled Bookings:", canceled_bookings)

print("Cancellation Rate:",
      round(cancellation_rate, 2), "%")

print("Average Room Price:",
      round(average_price, 2))

print("Most Reserved Room:",
      most_reserved_room)

print("Most Common Booking Channel:",
      most_common_channel)

# 7. Monthly bookings
print("\n===== MONTHLY BOOKINGS =====")

monthly_bookings = (
    data.groupby("arrival_month")
    .size()
    .sort_values(ascending=False)
)

print(monthly_bookings)
