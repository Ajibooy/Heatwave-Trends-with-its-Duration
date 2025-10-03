import pandas as pd
import matplotlib.pyplot as plt
import os
import numpy as np
# --- Config ---
data_dir = 'C:/Users/Aina Ajibola/Desktop/New folder'  # Ensure the path is correct
file_path = os.path.join(data_dir, 'hot5_temperature_baku_1940_2025.csv')  # Path to CSV file
# --- Load the CSV data ---
temperature_data = pd.read_csv(file_path)
# Convert 'Date' column to datetime format
temperature_data['Date'] = pd.to_datetime(temperature_data['Date'])
# Filter for the summer months (June, July, August)
summer_data = temperature_data[temperature_data['Date'].dt.month.isin([6, 7, 8])]
# Filter for the period 1940 to 2024
summer_data = summer_data[(summer_data['Date'].dt.year >= 1940) & (summer_data['Date'].dt.year <= 2024)]
# Set the P90 climatology value to the updated value
P90 = 28.75  # Updated P90 value
# Identify heatwave days (days where temperature exceeds P90)
summer_data['Exceeds_P90'] = summer_data['Temperature (°C)'] > P90
# Identify consecutive heatwave days
summer_data['Consecutive_Group'] = (summer_data['Exceeds_P90'] != summer_data['Exceeds_P90'].shift()).cumsum()
# Filter for consecutive heatwave days
heatwave_events = summer_data[summer_data['Exceeds_P90']]
# Group by consecutive heatwave events and get the first and last date for each event
heatwave_event_dates = heatwave_events.groupby('Consecutive_Group').agg(
    start_date=('Date', 'min'),
    end_date=('Date', 'max'),
    duration=('Consecutive_Group', 'size')
)
# Add the year(s) in which the heatwave occurred
heatwave_event_dates['years'] = heatwave_event_dates['start_date'].dt.year.astype(str) + ' to ' + heatwave_event_dates['end_date'].dt.year.astype(str)
# Filter for heatwave events lasting 3 or more consecutive days
valid_heatwaves = heatwave_event_dates[heatwave_event_dates['duration'] >= 3]
# Calculate the number of heatwave events per year
valid_heatwaves['year'] = valid_heatwaves['start_date'].dt.year
# Calculate the average duration of heatwaves per year
avg_duration_per_year = valid_heatwaves.groupby('year')['duration'].mean()
# Plot the bar plot of heatwave duration per year
plt.figure(figsize=(12, 6))
plt.bar(avg_duration_per_year.index, avg_duration_per_year.values, color='skyblue', label='Average Duration')
# Adding title and labels
plt.title('Average Heatwave Duration per Year (3+ Consecutive Days Exceeding P90)', fontsize=14)
plt.xlabel('Year', fontsize=12)
plt.ylabel('Average Duration (Days)', fontsize=12)
plt.xticks(rotation=45)  # Rotate x-axis labels for better visibility
plt.grid(axis='y', linestyle='--', alpha=0.7)
# Add a legend
plt.legend()
# Display the plot
plt.tight_layout()
plt.show()