import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Create output directory
os.makedirs("outputs/figures", exist_ok=True)

# Load datasets
orders = pd.read_csv("data/raw/olist_orders_dataset.csv")
payments = pd.read_csv("data/raw/olist_order_payments_dataset.csv")
order_items = pd.read_csv("data/raw/olist_order_items_dataset.csv")
products = pd.read_csv("data/raw/olist_products_dataset.csv")

# Convert order purchase date
orders["order_purchase_timestamp"] = pd.to_datetime(
    orders["order_purchase_timestamp"]
)

# Merge orders and payments
payment_data = payments.groupby("order_id")["payment_value"].sum().reset_index()
sales_data = orders.merge(payment_data, on="order_id", how="inner")

# Monthly sales
sales_data["month"] = sales_data["order_purchase_timestamp"].dt.to_period("M")
monthly_sales = sales_data.groupby("month")["payment_value"].sum()

# Merge product category information
product_data = order_items.merge(products, on="product_id", how="left")

category_sales = (
    product_data.groupby("product_category_name")["price"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

# Payment methods
payment_methods = payments.groupby("payment_type")["payment_value"].sum()

# Order statuses
order_status = orders["order_status"].value_counts()

# Create 2 x 2 subplot layout
fig, axes = plt.subplots(2, 2, figsize=(16, 13))

fig.suptitle(
    "E-COMMERCE SALES DATA ANALYSIS",
    fontsize=18,
    fontweight="bold"
)

# 1. Monthly Sales Trend
monthly_sales.plot(
    kind="line",
    marker="o",
    ax=axes[0, 0]
)
axes[0, 0].set_title("Monthly Sales Trend", fontsize=13, fontweight="bold")
axes[0, 0].set_xlabel("Month")
axes[0, 0].set_ylabel("Payment Value")
axes[0, 0].tick_params(axis="x", rotation=45)
axes[0, 0].grid(True, alpha=0.3)

# 2. Top Product Categories
category_sales.sort_values().plot(
    kind="barh",
    ax=axes[0, 1]
)
axes[0, 1].set_title("Top 10 Product Categories", fontsize=13, fontweight="bold")
axes[0, 1].set_xlabel("Product Item Price")
axes[0, 1].set_ylabel("Product Category")

# 3. Payment Method Distribution
payment_methods.plot(
    kind="bar",
    ax=axes[1, 0]
)
axes[1, 0].set_title("Payment Method Analysis", fontsize=13, fontweight="bold")
axes[1, 0].set_xlabel("Payment Method")
axes[1, 0].set_ylabel("Payment Value")
axes[1, 0].tick_params(axis="x", rotation=20)

# 4. Order Status Distribution
order_status.plot(
    kind="bar",
    ax=axes[1, 1]
)
axes[1, 1].set_title("Order Status Distribution", fontsize=13, fontweight="bold")
axes[1, 1].set_xlabel("Order Status")
axes[1, 1].set_ylabel("Number of Orders")
axes[1, 1].tick_params(axis="x", rotation=20)

# Adjust spacing
plt.subplots_adjust(
    left=0.10,
    right=0.95,
    top=0.90,
    bottom=0.12,
    hspace=0.65,
    wspace=0.35
)

# Save combined figure
plt.savefig(
    "outputs/figures/all_visualizations.png",
    dpi=300,
    bbox_inches="tight"
)

# Display all four charts in one window
plt.show()

print("All four visualizations displayed successfully!")
print("Combined figure saved in outputs/figures/")
