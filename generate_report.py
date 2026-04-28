import pandas as pd

appointments = pd.read_csv('../data/appointments.csv')

total = len(appointments)
completed = len(appointments[appointments['status'] == 'completed'])

print("Daily Report")
print("Total:", total)
print("Completed:", completed)
