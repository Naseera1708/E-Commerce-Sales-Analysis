import pandas as pd

# Load datasets
orders = pd.read_csv("data/processed/cleaned_orders.csv")
payments = pd.read_csv("data/raw/olist_order_payments_dataset.csv")

# Calculate total revenue
total_revenue = payments["payment_value"].sum()

# Calculate total orders
total_orders = orders["order_id"].nunique()

# Calculate average order value
average_order_value = total_revenue / total_orders

# Display sales analysis
print("========== E-COMMERCE SALES ANALYSIS ==========")

print(f"\nTotal Revenue: R$ {total_revenue:,.2f}")

print(f"Total Orders: {total_orders:,}")

print(f"Average Order Value: R$ {average_order_value:,.2f}")

print("\n========== ANALYSIS COMPLETED ==========")
