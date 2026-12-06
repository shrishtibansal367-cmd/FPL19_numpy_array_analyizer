
import pandas as pd

# Read number of records
n = int(input())

# Store records
data = []

for i in range(n):
    category, value = input().split()
    data.append({
        'Category': category,
        'Value': value
    })

# Create DataFrame
df = pd.DataFrame(data)

# Convert values into numeric
df['Value'] = pd.to_numeric(df['Value'], errors='coerce')

# Count missing values
missing_count = df['Value'].isna().sum()

# Replace missing values with category mean
df['Value'] = df.groupby('Category')['Value'].transform(
    lambda x: x.fillna(x.mean())
)

# Display number of missing values filled
print("Missing Values Filled:", missing_count)

# Calculate average of each category
summary = df.groupby('Category')['Value'].mean().reset_index()

# Sort categories alphabetically
summary = summary.sort_values(by='Category')

# Display averages with 2 decimal places
for index, row in summary.iterrows():
    print(row['Category'], f"{row['Value']:.2f}")

# Save cleaned data
df.to_csv('cleaned_data.csv', index=False)

print("Cleaned data saved successfully.")
