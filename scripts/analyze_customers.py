import pandas as pd

# Load datasets
customers = pd.read_csv("data/raw/olist_customers_dataset.csv")
orders = pd.read_csv("data/processed/cleaned_orders.csv")
payments = pd.read_csv("data/raw/olist_order_payments_dataset.csv")

# Calculate payment per order
order_payments = payments.groupby("order_id")[
    "payment_value"
].sum().reset_index()

# Merge orders with customer details
df = orders.merge(customers, on="customer_id", how="left")

# Merge payment information
df = df.merge(order_payments, on="order_id", how="left")

# Analyze unique customers
customer_analysis = df.groupby("customer_unique_id").agg(
    total_orders=("order_id", "nunique"),
    total_spending=("payment_value", "sum")
)

# Sort customers by spending
top_customers = customer_analysis.sort_values(
    "total_spending", ascending=False
).head(10)

print("TOTAL UNIQUE CUSTOMERS:", df["customer_unique_id"].nunique())

print("\nTOP 10 CUSTOMERS BY SPENDING:")
print(top_customers)

print("\nCUSTOMER ANALYSIS COMPLETED!")
