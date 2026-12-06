
import pandas as pd

# Read number of students
n = int(input())

data = []

# Read student records
for i in range(n):
    name, m1, m2, m3, attendance = input().split()

    data.append({
        'Name': name,
        'Mark1': int(m1),
        'Mark2': int(m2),
        'Mark3': int(m3),
        'Attendance': float(attendance)
    })

# Create DataFrame
df = pd.DataFrame(data)

# Calculate average of three subjects
df['Average'] = (
    df['Mark1'] + df['Mark2'] + df['Mark3']
) / 3

# Check Pass or Fail
df['Result'] = (
    (df['Mark1'] >= 40) &
    (df['Mark2'] >= 40) &
    (df['Mark3'] >= 40) &
    (df['Attendance'] >= 75)
).map({True: 'Pass', False: 'Fail'})

# Calculate class average
class_average = df['Average'].mean()

# Find topper (first student in case of tie)
topper_index = df['Average'].idxmax()
topper = df.loc[topper_index, 'Name']

# Count passed students
pass_count = (df['Result'] == 'Pass').sum()

# Find failed students in original order
failed_students = df.loc[
    df['Result'] == 'Fail', 'Name'
].tolist()

# Display results
print(f"Class Average: {class_average:.2f}")
print("Topper:", topper)
print("Passed Students:", pass_count)

if len(failed_students) == 0:
    print("Failed Students: None")
else:
    print("Failed Students:", ", ".join(failed_students))

# Save student report
df.to_csv('student_report.csv', index=False)

print("Student report saved successfully.")
