import pandas as pd

print("📊 Starting Enterprise Data Processing Pipeline...")

# Set up our data columns
raw_data = {
    'Customer_Name': ['Vishu', 'Alice', 'Bob'],
    'Salary': [120000, 85000, 150000]
}

# Turn that raw data into a Pandas spreadsheet dataframe
df = pd.DataFrame(raw_data)

# Calculate the average salary
avg_salary = df['Salary'].mean()

# Print the results out to the screen
print("\n--- Processed Spreadsheet ---")
print(df)
print(f"\n📈 Average Customer Salary: ${avg_salary:,.2f}")