import pandas as pd
import os

# Create documentation folder
os.makedirs("documentation", exist_ok=True)

# Load datasets
orders = pd.read_csv("data/processed/cleaned_orders.csv")
items = pd.read_csv("data/raw/olist_order_items_dataset.csv")
payments = pd.read_csv("data/raw/olist_order_payments_dataset.csv")
products = pd.read_csv("data/raw/olist_products_dataset.csv")
categories = pd.read_csv(
    "data/raw/product_category_name_translation.csv"
)

# Calculate sales metrics
total_revenue = payments["payment_value"].sum()
total_orders = orders["order_id"].nunique()
average_order_value = total_revenue / total_orders

# Find top-selling category by revenue
product_data = items.merge(products, on="product_id", how="left")
product_data = product_data.merge(
    categories, on="product_category_name", how="left"
)

product_data["category"] = (
    product_data["product_category_name_english"]
    .fillna(product_data["product_category_name"])
    .fillna("Unknown")
)

top_category = (
    product_data.groupby("category")["price"]
    .sum()
    .idxmax()
)

# Find most frequently used payment method
popular_payment = payments["payment_type"].value_counts().idxmax()

# Find most common order status
common_status = orders["order_status"].value_counts().idxmax()

# Generate business insights
insights = [
    "E-COMMERCE SALES DATA ANALYSIS - BUSINESS INSIGHTS",
    "=" * 55,
    "",
    f"1. Total Revenue: R$ {total_revenue:,.2f}",
    f"2. Total Orders: {total_orders:,}",
    f"3. Average Order Value: R$ {average_order_value:,.2f}",
    f"4. Highest Revenue Category: {top_category}",
    f"5. Most Used Payment Method: {popular_payment}",
    f"6. Most Common Order Status: {common_status}",
    "",
    "BUSINESS OBSERVATIONS",
    "-" * 30,
    f"- The business generated R$ {total_revenue:,.2f} in recorded payments.",
    f"- The average order value is R$ {average_order_value:,.2f}.",
    f"- {top_category} generated the highest product revenue.",
    f"- {popular_payment} was the most frequently used payment method.",
    f"- {common_status} was the most common order status.",
]

# Save insights to a text file
output_path = "documentation/business_insights.txt"

with open(output_path, "w", encoding="utf-8") as file:
    file.write("\n".join(insights))

print("\n".join(insights))
print("\nBusiness insights saved successfully!")
