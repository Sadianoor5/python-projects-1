import pandas as pd
import os
class Flight:
    def __init__(self, flight_num, delay_time):
        self.flight_num = flight_num
        self.delay_time = delay_time
    def check_severity(self):
        if 30 <= self.delay_time <= 60:
            print(f"Warning: Flight {self.flight_num} is moderately delayed.")
        elif self.delay_time > 60:
            print(f"Severe Warning: Flight {self.flight_num} is heavily delayed.")
df = pd.read_csv("arrivals.csv")
df = df.fillna(0)
delayed = df[df["Minutes_Delayed"] > 30]
max_row = delayed.loc[delayed["Minutes_Delayed"].idxmax()]
flight = Flight(max_row["Flight_Number"], max_row["Minutes_Delayed"])
flight.check_severity()
log_data = pd.DataFrame([{
    "Flight_Number": max_row["Flight_Number"],
    "Airline": max_row["Airline"],
    "Minutes_Delayed": max_row["Minutes_Delayed"]
}])
file_name = "severe_delays_log.csv"
if os.path.exists(file_name):
    existing = pd.read_csv(file_name)
    updated = pd.concat([existing, log_data], ignore_index=True)
else:
    updated = log_data
updated.to_csv(file_name, index=False)