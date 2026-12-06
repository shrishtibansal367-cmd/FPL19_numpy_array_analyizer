
import pandas as pd

# Read number of students
n = int(input())

# Store student records
data = []

for i in range(n):
    name, marks, attendance = input().split()

    data.append({
        'Name': name,
        'Marks': int(marks),
        'Attendance': float(attendance)
    })

# Create DataFrame
df = pd.DataFrame(data)

# Filter eligible students
eligible = df[
    (df['Marks'] >= 60) &
    (df['Attendance'] >= 75)
]

# Sort by marks descending and name ascending
eligible = eligible.sort_values(
    by=['Marks', 'Name'],
    ascending=[False, True]
)

# Display result
if eligible.empty:
    print("No Eligible Students")
else:
    print(eligible.to_string(index=False))
    print("Total Eligible Students:", len(eligible))

