import os
import pandas as pd

print("📊 Starting Dynamic Enterprise Data Processing Pipeline...")

# 1. Look at the outside of the box for a sticky note named 'LOAN_THRESHOLD'
# If the sticky note isn't there, fall back to a default of 100000
threshold_env = os.environ.get("LOAN_THRESHOLD", "100000")

# Environment variables always arrive as text. We must convert it to an integer number!
loan_threshold = int(threshold_env)
print(f"⚙️ Live Configuration Loaded! Loan Approval Threshold set to: ${loan_threshold:,}")

# 2. Set up our dataset
raw_data = {
    'Customer_Name': ['Vishu', 'Alice', 'Bob'],
    'Salary': [120000, 85000, 150000]
}
df = pd.DataFrame(raw_data)

print("\n--- Processing Loan Decisions ---")
# 3. Use our dynamic threshold variable instead of a hardcoded number!
for index, row in df.iterrows():
    if row['Salary'] > loan_threshold:
        print(f"🎉 {row['Customer_Name']} (Salary: ${row['Salary']:,}) -> APPROVED!")
    else:
        print(f"❌ {row['Customer_Name']} (Salary: ${row['Salary']:,}) -> REJECTED.")