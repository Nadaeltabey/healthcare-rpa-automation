import pandas as pd
from datetime import datetime, timedelta

appointments = pd.read_csv('../data/appointments.csv')
tomorrow = (datetime.now() + timedelta(days=1)).strftime('%Y-%m-%d')

filtered = appointments[appointments['date'] == tomorrow]

for _, row in filtered.iterrows():
    print(f"Reminder: {row['name']} - {row['phone']} - {row['date']}")
