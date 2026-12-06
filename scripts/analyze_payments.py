import pandas as pd

payments = pd.read_csv(
    "data/raw/olist_order_payments_dataset.csv"
)

# Payment method analysis
payment_analysis = payments.groupby(
    "payment_type"
).agg(
    total_transactions=("payment_type", "count"),
    total_revenue=("payment_value", "sum")
).sort_values("total_revenue", ascending=False)

print("PAYMENT METHOD ANALYSIS:")
print(payment_analysis)

# Order status analysis
orders = pd.read_csv("data/processed/cleaned_orders.csv")

print("\nORDER STATUS ANALYSIS:")
print(orders["order_status"].value_counts())

print("\nPAYMENT ANALYSIS COMPLETED!")
