# E-Commerce Sales Data Analysis

## 1. Project Overview

E-commerce platforms generate large volumes of data through customer orders, product purchases, payments, and transactions. Analyzing this data helps businesses understand customer purchasing patterns, evaluate sales performance, and identify opportunities for business improvement.

This project focuses on performing an in-depth analysis of an e-commerce dataset using Python. The analysis explores order details, product performance, customer purchasing behaviour, payment preferences, and sales trends.

The project also uses data visualization techniques to represent important findings through meaningful charts and graphs.

## 2. Project Objectives

The main objectives of this project are:

- To understand and explore the structure of an e-commerce dataset.
- To identify and handle missing values and duplicate records.
- To perform data cleaning and preprocessing.
- To calculate total sales, average order value, and total orders.
- To identify top-selling products and product categories.
- To analyze monthly and yearly sales trends.
- To examine customer-wise purchasing behaviour.
- To analyze different payment methods and order statuses.
- To identify product categories contributing to higher sales.
- To generate meaningful business insights through data visualization.

## 3. Dataset Description

This project uses the **Brazilian E-Commerce Public Dataset by Olist**, which is publicly available on Kaggle.

The dataset contains information about customer orders, products, sellers, payments, reviews, and geographical locations.

**Dataset Source:**

https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

The dataset consists of multiple CSV files, including:

- Orders Dataset
- Order Items Dataset
- Products Dataset
- Customers Dataset
- Order Payments Dataset
- Order Reviews Dataset
- Sellers Dataset
- Geolocation Dataset
- Product Category Translation Dataset

These datasets are used to perform different types of analysis throughout the project.

## 4. Tools and Technologies Used

The following tools and technologies are used:

| Tool / Technology | Purpose |
|---|---|
| Python | Programming and data analysis |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical data visualization |
| Visual Studio Code | Development environment |
| GitHub | Source code management and project hosting |

## 5. Project Workflow

The project follows a systematic data analysis workflow:

1. **Data Collection:** Obtain the e-commerce dataset from Kaggle.
2. **Data Exploration:** Examine dataset structure, columns, data types, and dimensions.
3. **Data Cleaning:** Identify and handle duplicate records and missing values.
4. **Data Preprocessing:** Convert date columns and prepare data for analysis.
5. **Sales Analysis:** Calculate important sales metrics and revenue patterns.
6. **Product Analysis:** Identify top-selling products and categories.
7. **Trend Analysis:** Examine monthly and yearly sales trends.
8. **Customer Analysis:** Understand customer purchasing behaviour.
9. **Payment Analysis:** Examine payment methods and order statuses.
10. **Data Visualization:** Create charts and graphs to represent findings.
11. **Business Insights:** Interpret the results and identify meaningful observations.

## 6. Key Analysis Performed

### 6.1 Data Exploration
- Examined dataset dimensions and column names.
- Identified data types and missing values.
- Checked for duplicate records.
- Generated descriptive statistical summaries.

### 6.2 Data Cleaning and Preprocessing
- Removed duplicate records where applicable.
- Converted date columns into appropriate datetime formats.
- Prepared datasets for further analysis.
- Saved the cleaned orders dataset for future use.

### 6.3 Sales Analysis
- Calculated total recorded payment value.
- Identified the total number of unique orders.
- Calculated average order value.
- Examined overall sales performance.

### 6.4 Product Analysis
- Identified the most frequently purchased products.
- Analyzed product category performance.
- Examined product-item price values.
- Identified categories contributing higher product sales value.

### 6.5 Sales Trend Analysis
- Analyzed monthly sales patterns.
- Examined yearly order trends.
- Identified changes in sales activity over time.

### 6.6 Customer Analysis
- Examined customer-wise order counts.
- Analyzed customer purchasing activity.
- Identified customers with higher recorded spending.

### 6.7 Payment and Order Status Analysis
- Examined different payment methods.
- Compared payment activity across payment types.
- Analyzed order statuses.
- Identified the distribution of order outcomes.

## 7. Data Visualization

Matplotlib and Seaborn are used to create meaningful visualizations.

The project includes the following visualizations:

- Monthly Sales Trend
- Top Performing Product Categories
- Payment Method Distribution
- Order Status Distribution

All generated charts are stored in the `outputs/figures/` directory.

## 8. Project Structure

```text
E-Commerce-Sales-Data-Analysis/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── outputs/
│   └── figures/
│
├── scripts/
│   ├── explore_data.py
│   ├── clean_data.py
│   ├── analyze_sales.py
│   ├── analyze_products.py
│   ├── analyze_trends.py
│   ├── analyze_customers.py
│   ├── analyze_payments.py
│   ├── visualize_data.py
│   └── generate_insights.py
│
├── documentation/
│   ├── business_insights.txt
│   └── E-Commerce_Sales_Analysis_Report.pdf
│
├── requirements.txt
├── README.md
└── .gitignore
```

## 9. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone <repository-url>
```

### Step 2: Navigate to the Project Directory

```bash
cd E-Commerce-Sales-Data-Analysis
```

### Step 3: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 4: Download the Dataset

Download the Brazilian E-Commerce Public Dataset from Kaggle and extract the required CSV files into the `data/raw/` directory.

### Step 5: Run the Python Scripts

Execute the scripts from the project root directory.

Example:

```bash
python scripts/explore_data.py
```

Other scripts can be executed similarly.

## 10. Expected Deliverables

The project includes the following deliverables:

- Raw e-commerce dataset files.
- Cleaned and processed dataset.
- Python source code for data analysis.
- Data visualization charts and graphs.
- Business insights and observations.
- Complete internship project report in PDF format.

## 11. Conclusion

This project demonstrates how Python-based data analysis techniques can be used to examine e-commerce data and extract useful business information.

Through data exploration, cleaning, analysis, and visualization, the project helps understand sales performance, product trends, customer purchasing behaviour, and payment preferences.

The findings can support better business understanding and data-driven decision-making.

## 12. Internship Information

**Internship Organization:**  
BASIXERA TECH INNOVATION PRIVATE LIMITED

**Project Title:**  
E-Commerce Sales Data Analysis

**Intern:**  
Naseera Parveen M Y

**Department:**  
Artificial Intelligence and Data Science

**Institution:**  
Sri Sairam Engineering College

**Location:**  
Chennai, Tamil Nadu, India
