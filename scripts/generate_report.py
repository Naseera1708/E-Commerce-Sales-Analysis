import os
import pandas as pd

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    PageBreak,
    Table,
    TableStyle,
    Image
)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont


# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_DIR = os.path.join(BASE_DIR, "data")
RAW_DIR = os.path.join(DATA_DIR, "raw")
PROCESSED_DIR = os.path.join(DATA_DIR, "processed")

FIGURES_DIR = os.path.join(BASE_DIR, "outputs", "figures")
DOC_DIR = os.path.join(BASE_DIR, "documentation")

os.makedirs(DOC_DIR, exist_ok=True)

OUTPUT_FILE = os.path.join(
    DOC_DIR,
    "E-Commerce_Sales_Analysis_Report.pdf"
)


# --------------------------------------------------
# 2. FONT SETTINGS
# --------------------------------------------------

FONT_DIR = os.path.join(BASE_DIR, "fonts")

try:
    pdfmetrics.registerFont(
        TTFont("TimesNewRoman", os.path.join(FONT_DIR, "times.ttf"))
    )
    pdfmetrics.registerFont(
        TTFont("TimesNewRoman-Bold", os.path.join(FONT_DIR, "timesbd.ttf"))
    )
    pdfmetrics.registerFont(
        TTFont("TimesNewRoman-Italic", os.path.join(FONT_DIR, "timesi.ttf"))
    )

    NORMAL_FONT = "TimesNewRoman"
    BOLD_FONT = "TimesNewRoman-Bold"
    ITALIC_FONT = "TimesNewRoman-Italic"

except Exception:
    NORMAL_FONT = "Times-Roman"
    BOLD_FONT = "Times-Bold"
    ITALIC_FONT = "Times-Italic"


# --------------------------------------------------
# 3. DOCUMENT SETTINGS
# --------------------------------------------------

doc = SimpleDocTemplate(
    OUTPUT_FILE,
    pagesize=A4,
    rightMargin=65,
    leftMargin=65,
    topMargin=60,
    bottomMargin=55
)

styles = getSampleStyleSheet()

main_heading = ParagraphStyle(
    "MainHeading",
    fontName=BOLD_FONT,
    fontSize=16,
    leading=21,
    alignment=TA_CENTER,
    spaceBefore=10,
    spaceAfter=15
)

sub_heading = ParagraphStyle(
    "SubHeading",
    fontName=BOLD_FONT,
    fontSize=14,
    leading=19,
    alignment=TA_LEFT,
    spaceBefore=12,
    spaceAfter=9
)

body_style = ParagraphStyle(
    "Body",
    fontName=NORMAL_FONT,
    fontSize=12,
    leading=17,
    alignment=TA_JUSTIFY,
    spaceAfter=10
)

cover_title = ParagraphStyle(
    "CoverTitle",
    fontName=BOLD_FONT,
    fontSize=17,
    leading=23,
    alignment=TA_CENTER
)

cover_company = ParagraphStyle(
    "CoverCompany",
    fontName=BOLD_FONT,
    fontSize=14,
    leading=20,
    alignment=TA_CENTER
)

cover_subtitle = ParagraphStyle(
    "CoverSubtitle",
    fontName=ITALIC_FONT,
    fontSize=14,
    leading=20,
    alignment=TA_CENTER
)

cover_details = ParagraphStyle(
    "CoverDetails",
    fontName=NORMAL_FONT,
    fontSize=12,
    leading=17,
    alignment=TA_CENTER
)


# --------------------------------------------------
# 4. PAGE NUMBER
# --------------------------------------------------

def add_page_number(canvas, document):
    page_number = canvas.getPageNumber()

    if page_number > 1:
        canvas.saveState()
        canvas.setFont(NORMAL_FONT, 10)
        canvas.drawCentredString(
            A4[0] / 2,
            28,
            str(page_number - 1)
        )
        canvas.restoreState()


# --------------------------------------------------
# 5. HELPER FUNCTIONS
# --------------------------------------------------

story = []


def add_heading(text):
    story.append(Paragraph(text.upper(), main_heading))


def add_subheading(text):
    story.append(Paragraph(text.upper(), sub_heading))


def add_paragraph(text):
    story.append(Paragraph(text, body_style))


def add_spacer(height=8):
    story.append(Spacer(1, height))


def add_numbered_list(items):
    for index, item in enumerate(items, start=1):
        add_paragraph(f"{index}. {item}")


def load_csv(filename, folder=RAW_DIR):
    path = os.path.join(folder, filename)

    if os.path.exists(path):
        return pd.read_csv(path)

    return pd.DataFrame()


def format_currency(value):
    return f"R$ {value:,.2f}"


def add_table(data, widths=None):
    table = Table(
        data,
        colWidths=widths,
        repeatRows=1,
        hAlign="LEFT"
    )

    table.setStyle(TableStyle([
        ("FONTNAME", (0, 0), (-1, -1), NORMAL_FONT),
        ("FONTNAME", (0, 0), (-1, 0), BOLD_FONT),
        ("FONTSIZE", (0, 0), (-1, -1), 10),
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))

    story.append(table)
    add_spacer(12)


def add_figure(filename, caption, width=6.0 * inch):
    path = os.path.join(FIGURES_DIR, filename)

    if os.path.exists(path):
        img = Image(path)
        img.drawWidth = width
        img.drawHeight = width * img.imageHeight / img.imageWidth
        img.hAlign = "CENTER"

        story.append(img)
        add_spacer(5)

        story.append(
            Paragraph(
                caption,
                ParagraphStyle(
                    "Caption",
                    fontName=ITALIC_FONT,
                    fontSize=10,
                    alignment=TA_CENTER,
                    leading=13
                )
            )
        )
        add_spacer(12)


# --------------------------------------------------
# 6. LOAD DATASETS
# --------------------------------------------------

orders = load_csv("olist_orders_dataset.csv")
items = load_csv("olist_order_items_dataset.csv")
products = load_csv("olist_products_dataset.csv")
customers = load_csv("olist_customers_dataset.csv")
payments = load_csv("olist_order_payments_dataset.csv")
reviews = load_csv("olist_order_reviews_dataset.csv")
sellers = load_csv("olist_sellers_dataset.csv")
category_translation = load_csv(
    "product_category_name_translation.csv"
)

cleaned_orders_path = os.path.join(
    PROCESSED_DIR,
    "cleaned_orders.csv"
)

if os.path.exists(cleaned_orders_path):
    cleaned_orders = pd.read_csv(cleaned_orders_path)
else:
    cleaned_orders = orders.copy()


# --------------------------------------------------
# 7. CALCULATE PROJECT METRICS
# --------------------------------------------------

total_orders = (
    orders["order_id"].nunique()
    if "order_id" in orders.columns else 0
)

total_customers = (
    customers["customer_unique_id"].nunique()
    if "customer_unique_id" in customers.columns else 0
)

total_products = (
    products["product_id"].nunique()
    if "product_id" in products.columns else 0
)

total_payment = (
    payments["payment_value"].sum()
    if "payment_value" in payments.columns else 0
)

average_order_value = (
    total_payment / total_orders
    if total_orders > 0 else 0
)

duplicate_count = (
    orders.duplicated().sum()
    if not orders.empty else 0
)

missing_count = (
    cleaned_orders.isnull().sum().sum()
    if not cleaned_orders.empty else 0
)

if not items.empty and "price" in items.columns:
    product_value = items["price"].sum()
else:
    product_value = 0


# --------------------------------------------------
# 8. COVER PAGE
# --------------------------------------------------

add_spacer(35)

add_paragraph = add_paragraph

story.append(
    Paragraph(
        "E-COMMERCE SALES DATA ANALYSIS",
        cover_title
    )
)

add_spacer(30)

story.append(
    Paragraph(
        "BASIXERA TECH INNOVATION PRIVATE LIMITED",
        cover_company
    )
)

add_spacer(35)

story.append(
    Paragraph(
        "Internship Project Report",
        cover_subtitle
    )
)

add_spacer(35)

cover_information = [
    ("Submitted By", "Naseera Parveen M Y"),
    ("Degree", "B.Tech – Artificial Intelligence and Data Science"),
    ("Academic Year", "Second Year"),
    ("Institution", "Sri Sairam Engineering College"),
    ("Location", "Chennai, Tamil Nadu"),
    ("Technologies Used", "Python | Pandas | NumPy | Matplotlib | Seaborn")
]

for label, value in cover_information:
    story.append(
        Paragraph(f"<b>{label}</b>", cover_details)
    )
    story.append(
        Paragraph(value, cover_details)
    )
    add_spacer(15)

story.append(PageBreak())


# --------------------------------------------------
# 9. INTRODUCTION
# --------------------------------------------------

add_heading("1. Introduction")

add_paragraph(
    "E-commerce platforms have become an important part of modern "
    "business operations. They allow customers to purchase products "
    "online through digital platforms and provide businesses with "
    "valuable information about orders, payments, customers, and products."
)

add_paragraph(
    "Analyzing e-commerce data helps businesses understand customer "
    "purchasing behavior, product performance, sales patterns, and "
    "payment preferences."
)

add_paragraph(
    "This project focuses on exploring, cleaning, analyzing, and "
    "visualizing e-commerce data using Python libraries. It examines "
    "sales performance, product categories, customer purchases, "
    "monthly trends, payment methods, and order statuses."
)


# --------------------------------------------------
# 10. PROJECT OVERVIEW
# --------------------------------------------------

add_heading("2. Project Overview")

add_paragraph(
    "The E-Commerce Sales Data Analysis project aims to examine "
    "e-commerce transaction data and identify meaningful business "
    "insights through data analysis and visualization."
)

add_paragraph(
    "Python is used as the primary programming language. Libraries "
    "such as Pandas, NumPy, Matplotlib, and Seaborn are used to "
    "process datasets, perform calculations, and create graphical "
    "representations."
)

add_paragraph(
    "The project provides practical experience in data handling, "
    "data preprocessing, exploratory data analysis, and business "
    "data visualization."
)


# --------------------------------------------------
# 11. PROBLEM STATEMENT
# --------------------------------------------------

add_heading("3. Problem Statement")

add_paragraph(
    "E-commerce platforms generate large volumes of information "
    "through customer orders, product purchases, payments, and "
    "transactions. Understanding this information manually is "
    "difficult and time-consuming."
)

add_paragraph(
    "Businesses require a systematic approach to identify sales "
    "patterns, customer preferences, popular products, and payment "
    "trends."
)

add_paragraph(
    "This project addresses the problem by applying data cleaning, "
    "exploratory data analysis, statistical calculations, and data "
    "visualization techniques to an e-commerce dataset."
)


# --------------------------------------------------
# 12. OBJECTIVES
# --------------------------------------------------

add_heading("4. Objectives of the Project")

add_paragraph("The main objectives of this project are:")

add_numbered_list([
    "To understand the structure and characteristics of the e-commerce dataset.",
    "To explore the available columns, data types, and records.",
    "To identify and handle missing values and duplicate records.",
    "To perform data cleaning and preprocessing.",
    "To calculate total recorded payment value and average order value.",
    "To identify top-selling products and product categories.",
    "To analyze monthly and yearly sales trends.",
    "To understand customer purchasing behavior.",
    "To analyze different payment methods and order statuses.",
    "To identify high-value product categories.",
    "To create meaningful visualizations using Matplotlib and Seaborn.",
    "To interpret the findings and present useful business insights."
])


# --------------------------------------------------
# 13. DATASET DESCRIPTION
# --------------------------------------------------

add_heading("5. Dataset Description")

add_paragraph(
    "The dataset used in this project is the Brazilian E-Commerce "
    "Public Dataset by Olist, obtained from Kaggle. It contains "
    "information about customer orders, products, payments, "
    "reviews, and sellers."
)

add_paragraph(
    f"The orders dataset contains {len(orders)} records and "
    f"{len(orders.columns) if not orders.empty else 0} columns."
)

dataset_attributes = [
    ["Attribute", "Description"],
    ["order_id", "Unique identification number assigned to each order."],
    ["customer_id", "Unique identification number assigned to a customer record."],
    ["order_status", "Current status of the order."],
    ["order_purchase_timestamp", "Date and time when the order was placed."],
    ["order_delivered_customer_date", "Date when the order was delivered."],
    ["product_id", "Unique identification number assigned to a product."],
    ["price", "Price of the purchased product."],
    ["freight_value", "Delivery or freight cost associated with the item."],
    ["payment_type", "Method used by the customer to make payment."],
    ["payment_value", "Recorded value of a payment."],
    ["customer_unique_id", "Unique identification number for a customer across orders."]
]

add_table(dataset_attributes, [2.0 * inch, 4.3 * inch])


# --------------------------------------------------
# 14. TOOLS AND TECHNOLOGIES
# --------------------------------------------------

add_heading("6. Tools and Technologies Used")

tools = [
    ("6.1 PYTHON",
     "Python is the primary programming language used in this project. "
     "It provides an effective environment for data processing, "
     "analysis, and visualization."),

    ("6.2 PANDAS",
     "Pandas is used for loading, organizing, cleaning, and "
     "manipulating the e-commerce datasets."),

    ("6.3 NUMPY",
     "NumPy is used for numerical operations and mathematical "
     "calculations during data analysis."),

    ("6.4 MATPLOTLIB",
     "Matplotlib is used to create graphs and charts that represent "
     "the results of the analysis."),

    ("6.5 SEABORN",
     "Seaborn is used to create statistical visualizations and "
     "improve the presentation of analytical results."),

    ("6.6 VISUAL STUDIO CODE",
     "Visual Studio Code is used as the development environment "
     "for writing, executing, and managing Python scripts.")
]

for heading, content in tools:
    add_subheading(heading)
    add_paragraph(content)


# --------------------------------------------------
# 15. DATA EXPLORATION
# --------------------------------------------------

add_heading("7. Data Exploration")

add_paragraph(
    "Data exploration is the initial stage of the project. It helps "
    "understand the structure and characteristics of the dataset "
    "before performing detailed analysis."
)

add_paragraph(
    "The datasets are loaded using Pandas. The first few records "
    "are displayed to understand the structure and format of the data."
)

add_paragraph(
    "The number of rows and columns, column names, and data types "
    "are examined. Statistical summaries are also generated to "
    "identify important characteristics."
)

exploration_data = [
    ["Dataset", "Number of Records", "Number of Columns"],
    ["Orders", str(len(orders)), str(len(orders.columns)) if not orders.empty else "0"],
    ["Order Items", str(len(items)), str(len(items.columns)) if not items.empty else "0"],
    ["Products", str(len(products)), str(len(products.columns)) if not products.empty else "0"],
    ["Customers", str(len(customers)), str(len(customers.columns)) if not customers.empty else "0"],
    ["Payments", str(len(payments)), str(len(payments.columns)) if not payments.empty else "0"],
    ["Reviews", str(len(reviews)), str(len(reviews.columns)) if not reviews.empty else "0"]
]

add_table(exploration_data, [2.0 * inch, 2.0 * inch, 2.0 * inch])


# --------------------------------------------------
# 16. DATA CLEANING
# --------------------------------------------------

add_heading("8. Data Cleaning and Preprocessing")

add_paragraph(
    "Data cleaning is an important step that improves the quality "
    "and reliability of the dataset. The available records are "
    "examined for missing values, duplicate records, and incorrect "
    "data formats."
)

add_subheading("8.1 HANDLING MISSING VALUES")

add_paragraph(
    "Missing values are identified using Pandas functions. The "
    "missing-value count is examined to understand which columns "
    "contain incomplete information. Missing values are retained "
    "where they cannot be safely replaced without changing the "
    "meaning of the data."
)

add_subheading("8.2 REMOVING DUPLICATE RECORDS")

add_paragraph(
    f"The orders dataset contains {duplicate_count} duplicate "
    "records before cleaning. Duplicate records are identified "
    "to prevent repeated information from affecting the analysis."
)

add_subheading("8.3 DATE CONVERSION")

add_paragraph(
    "Date and time columns are converted into suitable datetime "
    "formats to support monthly and yearly trend analysis."
)

add_subheading("8.4 SAVING THE CLEANED DATASET")

add_paragraph(
    "After preprocessing, the cleaned orders dataset is saved "
    "separately in CSV format. This processed dataset is used "
    "for further analysis."
)

add_paragraph(
    f"The cleaned orders dataset contains {missing_count} missing "
    "values in total. Missing values are not automatically removed "
    "from every column."
)


# --------------------------------------------------
# 17. EXPLORATORY DATA ANALYSIS
# --------------------------------------------------

add_heading("9. Exploratory Data Analysis")

add_paragraph(
    "Exploratory Data Analysis (EDA) is performed to understand "
    "the patterns, relationships, and characteristics present "
    "in the e-commerce dataset."
)

add_paragraph(
    "The analysis focuses on sales performance, product categories, "
    "customer purchases, monthly trends, payment methods, and "
    "order statuses."
)

add_paragraph(
    "EDA helps transform raw data into meaningful information "
    "and supports better interpretation of business performance."
)


# --------------------------------------------------
# 18. SALES ANALYSIS
# --------------------------------------------------

add_heading("10. Sales and Revenue Analysis")

add_paragraph(
    "Sales analysis examines the overall purchasing activity "
    "recorded in the e-commerce dataset. Payment information is "
    "used to calculate the total recorded payment value and "
    "average order value."
)

sales_data = [
    ["Metric", "Result"],
    ["Total Orders", f"{total_orders:,}"],
    ["Total Customers", f"{total_customers:,}"],
    ["Total Recorded Payment Value", format_currency(total_payment)],
    ["Average Order Value", format_currency(average_order_value)]
]

add_table(sales_data, [3.0 * inch, 2.5 * inch])

add_paragraph(
    "The average order value is calculated by dividing the total "
    "recorded payment value by the number of unique orders. "
    "Payment values represent recorded payments and should be "
    "interpreted separately from product-item price totals."
)


# --------------------------------------------------
# 19. PRODUCT ANALYSIS
# --------------------------------------------------

add_heading("11. Product and Category Analysis")

add_paragraph(
    "Product analysis identifies the products and categories "
    "that contribute significantly to purchasing activity. "
    "Order item information is combined with product details "
    "to examine product performance."
)

if not items.empty and "product_id" in items.columns:
    top_products = (
        items.groupby("product_id")
        .size()
        .sort_values(ascending=False)
        .head(10)
    )

    product_table = [["Product ID", "Number of Purchases"]]

    for product_id, quantity in top_products.items():
        product_table.append([str(product_id), str(quantity)])

    add_table(product_table, [3.0 * inch, 2.5 * inch])

    add_paragraph(
        "The table presents the ten products with the highest "
        "number of order-item records."
    )

else:
    add_paragraph(
        "Product-level results could not be calculated because "
        "the required order-item dataset is unavailable."
    )


# --------------------------------------------------
# 20. CUSTOMER ANALYSIS
# --------------------------------------------------

add_heading("12. Customer Purchasing Analysis")

add_paragraph(
    "Customer analysis helps understand purchasing behavior "
    "by examining the number of orders and spending associated "
    "with individual customers."
)

add_paragraph(
    f"The customer dataset contains {total_customers:,} unique "
    "customer identifiers. Customer-wise purchasing information "
    "helps identify frequent buyers and customers with higher "
    "recorded spending."
)


# --------------------------------------------------
# 21. PAYMENT AND ORDER STATUS
# --------------------------------------------------

add_heading("13. Payment Methods and Order Status Analysis")

add_paragraph(
    "Payment analysis examines the different payment methods "
    "used by customers. It helps understand customer payment "
    "preferences and the distribution of recorded transactions."
)

if not payments.empty and "payment_type" in payments.columns:
    payment_counts = payments["payment_type"].value_counts().head(10)

    payment_table = [["Payment Method", "Number of Records"]]

    for method, count in payment_counts.items():
        payment_table.append([str(method), str(count)])

    add_table(payment_table, [3.0 * inch, 2.5 * inch])

add_paragraph(
    "Order status analysis examines the different stages of "
    "orders, including delivered, shipped, canceled, and other "
    "available statuses. This helps understand order processing "
    "and completion patterns."
)

if not orders.empty and "order_status" in orders.columns:
    status_counts = orders["order_status"].value_counts()

    status_table = [["Order Status", "Number of Orders"]]

    for status, count in status_counts.items():
        status_table.append([str(status), str(count)])

    add_table(status_table, [3.0 * inch, 2.5 * inch])


# --------------------------------------------------
# 22. SALES TREND ANALYSIS
# --------------------------------------------------

add_heading("14. Monthly and Yearly Sales Trend Analysis")

add_paragraph(
    "Sales trend analysis examines how purchasing activity "
    "changes over time. Order purchase timestamps are used "
    "to identify monthly and yearly patterns."
)

add_paragraph(
    "Monthly analysis helps identify changes in purchasing "
    "activity across different months, while yearly analysis "
    "provides a broader view of historical sales patterns."
)

add_paragraph(
    "These trends can help businesses understand periods "
    "of higher and lower purchasing activity."
)


# --------------------------------------------------
# 23. DATA VISUALIZATION
# --------------------------------------------------

add_heading("15. Data Visualization")

add_paragraph(
    "Data visualization presents the results of the analysis "
    "through graphical representations. Matplotlib and Seaborn "
    "are used to create different charts."
)

add_subheading("15.1 MONTHLY SALES TREND")

add_paragraph(
    "A line chart represents the monthly sales trend and helps "
    "identify changes in purchasing activity over time."
)

add_figure(
    "monthly_sales.png",
    "Figure 15.1: Monthly Sales Trend."
)

add_subheading("15.2 TOP PRODUCT CATEGORIES")

add_paragraph(
    "A bar chart displays the product categories with higher "
    "item-price totals."
)

add_figure(
    "top_categories.png",
    "Figure 15.2: Top Product Categories."
)

add_subheading("15.3 PAYMENT METHOD DISTRIBUTION")

add_paragraph(
    "A chart represents the distribution of different payment "
    "methods used in the dataset."
)

add_figure(
    "payment_methods.png",
    "Figure 15.3: Payment Method Distribution."
)

add_subheading("15.4 ORDER STATUS DISTRIBUTION")

add_paragraph(
    "A chart displays the distribution of orders across "
    "different order statuses."
)

add_figure(
    "order_status.png",
    "Figure 15.4: Order Status Distribution."
)


# --------------------------------------------------
# 24. KEY FINDINGS
# --------------------------------------------------

add_heading("16. Key Findings and Observations")

add_paragraph(
    "The following metrics summarize the e-commerce dataset "
    "and the results calculated during the project:"
)

findings = [
    f"The orders dataset contains {len(orders):,} records.",
    f"The dataset contains {total_orders:,} unique orders.",
    f"The customer dataset contains {total_customers:,} unique customers.",
    f"The product dataset contains {total_products:,} unique products.",
    f"The total recorded payment value is {format_currency(total_payment)}.",
    f"The average order value is {format_currency(average_order_value)}.",
    f"The product-item price total is {format_currency(product_value)}."
]

add_numbered_list(findings)

add_paragraph(
    "The visualizations make the identified patterns easier "
    "to understand and interpret. These findings provide an "
    "overview of customer purchases, product performance, "
    "and payment activity."
)


# --------------------------------------------------
# 25. CONCLUSION
# --------------------------------------------------

add_heading("17. Conclusion")

add_paragraph(
    "The E-Commerce Sales Data Analysis project demonstrates "
    "how Python can be used to explore, clean, analyze, and "
    "visualize real-world e-commerce data."
)

add_paragraph(
    "Through data preprocessing and exploratory data analysis, "
    "useful information is obtained about sales performance, "
    "product categories, customer purchases, payment methods, "
    "and order statuses."
)

add_paragraph(
    "The use of Pandas, NumPy, Matplotlib, and Seaborn makes "
    "the analysis organized and effective."
)

add_paragraph(
    "Overall, this project provides practical experience in "
    "data analysis and improves understanding of data cleaning, "
    "statistical calculations, and visualization techniques."
)


# --------------------------------------------------
# 26. FUTURE ENHANCEMENTS
# --------------------------------------------------

add_heading("18. Future Enhancements")

add_paragraph(
    "The project can be improved further by introducing "
    "additional analytical techniques and interactive features."
)

add_numbered_list([
    "Develop an interactive dashboard using Streamlit or Power BI.",
    "Perform detailed customer segmentation.",
    "Analyze customer retention and repeat purchases.",
    "Study seasonal purchasing patterns.",
    "Compare seller performance across different regions.",
    "Apply machine learning techniques for sales forecasting.",
    "Develop product recommendation models.",
    "Create additional visualizations for better interpretation."
])


# --------------------------------------------------
# 27. REFERENCES
# --------------------------------------------------

add_heading("19. References")

references = [
    "Kaggle - Brazilian E-Commerce Public Dataset by Olist: "
    "https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce",

    "Python Documentation: https://docs.python.org/3/",

    "Pandas Documentation: https://pandas.pydata.org/docs/",

    "NumPy Documentation: https://numpy.org/doc/",

    "Matplotlib Documentation: https://matplotlib.org/stable/",

    "Seaborn Documentation: https://seaborn.pydata.org/"
]

add_numbered_list(references)


# --------------------------------------------------
# 28. GENERATE PDF
# --------------------------------------------------

doc.build(
    story,
    onFirstPage=add_page_number,
    onLaterPages=add_page_number
)

print("\nReport generated successfully!")
print(f"PDF Location: {OUTPUT_FILE}")
