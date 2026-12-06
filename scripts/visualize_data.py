import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create output folder
os.makedirs("outputs/figures", exist_ok=True)

sns.set_theme(style="whitegrid")

# Load datasets
orders = pd.read_csv("data/processed/cleaned_orders.csv")
items = pd.read_csv("data/raw/olist_order_items_dataset.csv")
products = pd.read_csv("data/raw/olist_products_dataset.csv")
payments = pd.read_csv("data/raw/olist_order_payments_dataset.csv")
categories = pd.read_csv(
    "data/raw/product_category_name_translation.csv"
)

# Convert purchase timestamp
orders["order_purchase_timestamp"] = pd.to_datetime(
    orders["order_purchase_timestamp"],
    errors="coerce"
)

# Merge order and payment data
order_payments = payments.groupby("order_id")[
    "payment_value"
].sum().reset_index()

sales = orders.merge(order_payments, on="order_id", how="left")
sales = sales.dropna(subset=["order_purchase_timestamp"])

# 1. Monthly Sales Trend
sales["month"] = sales["order_purchase_timestamp"].dt.to_period("M")
monthly_sales = sales.groupby("month")["payment_value"].sum()

plt.figure(figsize=(12, 6))
monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly E-Commerce Sales Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (R$)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("outputs/figures/monthly_sales.png")
plt.close()

# 2. Top 10 Product Categories
product_data = items.merge(products, on="product_id", how="left")
product_data = product_data.merge(
    categories, on="product_category_name", how="left"
)

product_data["category"] = (
    product_data["product_category_name_english"]
    .fillna(product_data["product_category_name"])
    .fillna("Unknown")
)

top_categories = (
    product_data.groupby("category")["price"]
    .sum()
    .nlargest(10)
    .sort_values()
)

plt.figure(figsize=(12, 6))
sns.barplot(x=top_categories.values, y=top_categories.index)
plt.title("Top 10 Product Categories by Revenue")
plt.xlabel("Revenue (R$)")
plt.ylabel("Product Category")
plt.tight_layout()
plt.savefig("outputs/figures/top_categories.png")
plt.close()

# 3. Payment Method Distribution
payment_counts = payments["payment_type"].value_counts()

plt.figure(figsize=(8, 6))
payment_counts.plot(kind="pie", autopct="%1.1f%%")
plt.title("Payment Method Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig("outputs/figures/payment_methods.png")
plt.close()

# 4. Order Status Distribution
order_counts = orders["order_status"].value_counts()

plt.figure(figsize=(10, 6))
sns.barplot(x=order_counts.index, y=order_counts.values)
plt.title("Order Status Distribution")
plt.xlabel("Order Status")
plt.ylabel("Number of Orders")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("outputs/figures/order_status.png")
plt.close()

print("All visualizations generated successfully!")
print("Check the outputs/figures folder.")
