import pandas as pd
from io import StringIO

# --- 1. Simulate Loading the Data ---
# In a real scenario, you would use: df = pd.read_csv('formatted_sales.csv')
# For this example, we'll create the data in memory.
# This data represents the cleaned file of ONLY Pink Morsel sales.

csv_data = """sales,date,region
12.50,2021-01-01,North
15.00,2021-01-05,South
10.00,2021-01-10,North
22.50,2021-01-14,West
18.00,2021-01-15,South
24.00,2021-01-20,North
12.00,2021-01-25,East
30.00,2021-01-30,West
"""

df = pd.read_csv(StringIO(csv_data))


# --- 2. Prepare the Data ---
# Convert the 'date' column from a string into a proper datetime object.
# This is crucial for filtering and analysis.
df['date'] = pd.to_datetime(df['date'])


# --- 3. Split Data into Before and After Periods ---
price_increase_date = pd.to_datetime('2021-01-15')

# Use boolean indexing to create two new DataFrames.
before_df = df[df['date'] < price_increase_date]
after_df = df[df['date'] >= price_increase_date]


# --- 4. Perform the Analysis ---
# Calculate the total sales for each period.
total_sales_before = before_df['sales'].sum()
total_sales_after = after_df['sales'].sum()


# --- 5. Print the Results and Conclusion ---
print("--- Soul Foods: Pink Morsel Sales Analysis ---")
print(f"Price increased on: {price_increase_date.date()}\n")

# Display the data for each period
print("Sales Before Price Increase:")
print(before_df)
print("\nSales After Price Increase:")
print(after_df)

# Print a summary table
summary = {
    'Period': ['Before', 'After'],
    'Total Sales': [f"${total_sales_before:,.2f}", f"${total_sales_after:,.2f}"]
}
summary_df = pd.DataFrame(summary).set_index('Period')
print("\n--- Summary ---")
print(summary_df)


# Print the final conclusion
print("\n--- Conclusion ---")
if total_sales_before > total_sales_after:
    print("✅ Sales were HIGHER BEFORE the price increase.")
elif total_sales_after > total_sales_before:
    print("✅ Sales were HIGHER AFTER the price increase.")
else:
    print("✅ Sales were the same before and after the price increase.")
