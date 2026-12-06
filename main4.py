
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Read number of records
n = int(input())

# Store sales records
data = []

for i in range(n):
    label, sales = input().split()
    data.append({
        'Label': label,
        'Sales': float(sales)
    })

# Create DataFrame
df = pd.DataFrame(data)

# Calculate total sales
total_sales = df['Sales'].sum()

# Find highest sales (idxmax selects first occurrence)
max_index = df['Sales'].idxmax()
highest_label = df.loc[max_index, 'Label']

# Display results
print(f"Total Sales: {total_sales:.2f}")
print("Highest Sales Label:", highest_label)

# Create position numbers to preserve input order
positions = list(range(n))

# Matplotlib Line Chart
plt.figure(figsize=(8, 5))
plt.plot(positions, df['Sales'], marker='o')
plt.title("Sales Line Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.xticks(positions, df['Label'])
plt.tight_layout()
plt.savefig("sales_line.png")
plt.close()

# Seaborn Bar Chart
plt.figure(figsize=(8, 5))
sns.barplot(data=df, x=positions, y='Sales')
plt.title("Sales Bar Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.xticks(positions, df['Label'])
plt.tight_layout()
plt.savefig("sales_bar.png")
plt.close()

print("Charts saved successfully.")
