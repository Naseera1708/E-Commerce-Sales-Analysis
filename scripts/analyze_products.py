import pandas as pd

# Load datasets
items = pd.read_csv("data/raw/olist_order_items_dataset.csv")
products = pd.read_csv("data/raw/olist_products_dataset.csv")
categories = pd.read_csv(
    "data/raw/product_category_name_translation.csv"
)

# Merge order items with product details
df = items.merge(products, on="product_id", how="left")

# Add English category names
df = df.merge(
    categories,
    on="product_category_name",
    how="left"
)

# Calculate total quantity sold
total_quantity = len(df)

print("========== PRODUCT ANALYSIS ==========")
print("\nTotal Products Sold:", total_quantity)

# Top 10 best-selling products
top_products = (
    df.groupby("product_id")
    .agg(
        quantity_sold=("order_item_id", "count"),
        revenue=("price", "sum")
    )
    .sort_values("quantity_sold", ascending=False)
    .head(10)
)

print("\nTOP 10 BEST-SELLING PRODUCTS:")
print(top_products)

# Top 10 categories by revenue
df["category"] = df["product_category_name_english"].fillna(
    df["product_category_name"]
)

top_categories = (
    df.groupby("category")["price"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTOP 10 CATEGORIES BY REVENUE:")
print(top_categories)

print("\n========== ANALYSIS COMPLETED ==========")
