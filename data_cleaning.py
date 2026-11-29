

import pandas as pd

# 1. Load the original dataset
data = pd.read_csv("data/Hotel Reservations.csv")

# 2. Create a copy to preserve the original data
cleaned_data = data.copy()

# 3. Create a proper arrival date
cleaned_data["arrival_day"] = cleaned_data["arrival_date"]

cleaned_data["arrival_date"] = pd.to_datetime(
    {
        "year": cleaned_data["arrival_year"],
        "month": cleaned_data["arrival_month"],
        "day": cleaned_data["arrival_day"]
    },
    errors="coerce"
)

# 4. Identify invalid arrival dates
cleaned_data["invalid_arrival_date"] = (
    cleaned_data["arrival_date"].isna()
)

# 5. Identify bookings with zero adults
cleaned_data["zero_adults_flag"] = (
    cleaned_data["no_of_adults"] == 0
)

# 6. Identify bookings with zero room price
cleaned_data["zero_price_flag"] = (
    cleaned_data["avg_price_per_room"] == 0
)

# 7. Identify complementary bookings
cleaned_data["is_complementary_booking"] = (
    cleaned_data["market_segment_type"] == "Complementary"
)

# 8. Calculate total guests
cleaned_data["total_guests"] = (
    cleaned_data["no_of_adults"] +
    cleaned_data["no_of_children"]
)

# 9. Calculate total nights
cleaned_data["total_nights"] = (
    cleaned_data["no_of_weekend_nights"] +
    cleaned_data["no_of_week_nights"]
)

# 10. Save the prepared dataset
cleaned_data.to_csv(
    "data/hotel_reservations_cleaned.csv",
    index=False
)

# 11. Display cleaning results
print("Original Dataset Shape:", data.shape)
print("Prepared Dataset Shape:", cleaned_data.shape)

print("\nInvalid Arrival Dates:",
      cleaned_data["invalid_arrival_date"].sum())

print("Zero Adults:",
      cleaned_data["zero_adults_flag"].sum())

print("Zero Room Prices:",
      cleaned_data["zero_price_flag"].sum())

print("\nPrepared Dataset Saved Successfully!")
