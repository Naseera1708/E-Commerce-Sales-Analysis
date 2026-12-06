import pandas as pd

# Load datasets
orders = pd.read_csv("data/processed/cleaned_orders.csv")
payments = pd.read_csv("data/raw/olist_order_payments_dataset.csv")

# Convert purchase date
orders["order_purchase_timestamp"] = pd.to_datetime(
    orders["order_purchase_timestamp"],
    errors="coerce"
)

# Calculate total payment per order
order_payments = payments.groupby("order_id")[
    "payment_value"
].sum().reset_index()

# Merge orders and payments
df = orders.merge(order_payments, on="order_id", how="left")

# Remove rows without purchase dates
df = df.dropna(subset=["order_purchase_timestamp"])

# Monthly sales
df["month"] = df["order_purchase_timestamp"].dt.to_period("M")

monthly_sales = df.groupby("month")["payment_value"].sum()

print("MONTHLY SALES:")
print(monthly_sales)

# Yearly sales
df["year"] = df["order_purchase_timestamp"].dt.year

yearly_sales = df.groupby("year")["payment_value"].sum()

print("\nYEARLY SALES:")
print(yearly_sales)

print("\nSALES TREND ANALYSIS COMPLETED!")
