import pandas as pd

# Load the orders dataset
file_path = "data/raw/olist_orders_dataset.csv"

df = pd.read_csv(file_path)

# Display the first five rows
print("FIRST FIVE ROWS:")
print(df.head())

# Display dataset information
print("\nDATASET INFORMATION:")
print(df.info())

# Display number of rows and columns
print("\nDATASET SHAPE:")
print(df.shape)

# Display column names
print("\nCOLUMN NAMES:")
print(df.columns)

# Display data types
print("\nDATA TYPES:")
print(df.dtypes)

# Check missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())

# Check duplicate records
print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())

# Display statistical summary
print("\nSTATISTICAL SUMMARY:")
print(df.describe(include="all"))