
# Hotel Grand Stay – Business Intelligence Dashboard

## Project Overview
Hotel Grand Stay is an interactive Business Intelligence Dashboard designed to analyze hotel booking data and support better business decisions.

The dashboard helps users understand booking trends, cancellation patterns, room performance, and customer booking behavior through interactive visualizations and key performance indicators.

## Business Problem
Hotels need to monitor booking activity and cancellations to identify patterns, evaluate performance, and make more informed operational decisions.

This project transforms raw hotel reservation data into meaningful insights using data cleaning, analysis, and interactive visualization.

## Dataset
- Dataset: Hotel Reservations Classification Dataset
- Source: Kaggle
- Total Records: 36,275 bookings
- Original Features: 19 columns

## Key Features
- Interactive filters for arrival month, room type, and booking channel.
- KPI cards showing total bookings, canceled bookings, cancellation rate, and average room price.
- Interactive charts for monthly booking trends, booking status, and cancellation rates by market segment.
- Automated business insights based on filtered data.
- Download filtered booking records as a CSV file.

## Data Preparation
The dataset was prepared using Python and Pandas.

Additional features include:
- Total guests
- Total nights
- Arrival date validation
- Zero-adult booking flags
- Zero-price booking flags
- Complimentary booking identification

## Technologies Used
- Python
- Pandas
- NumPy
- Plotly
- Streamlit

## How to Run the Project

1. Install the required packages:

   pip install -r requirements.txt

2. Run the dashboard:

   streamlit run app.py

## Project Structure
- app.py: Main Streamlit dashboard
- data_cleaning.py: Data preparation and cleaning
- visualizations.py: Data visualization
- data/: Dataset files
- assets/: Dashboard images and logo
- .streamlit/: Dashboard theme configuration

## Project Purpose
This project demonstrates how Business Intelligence tools can transform raw business data into interactive reports and actionable insights.


## Project Links

- **Live Dashboard:** [Hotel Grand Stay](https://hotel-grand-stay-bi-dashboard.streamlit.app/)
- **GitHub Repository:** [View Source Code](https://github.com/mariameldardery431-dot/Hotel-Grand-Stay-BI-Dashboard)
