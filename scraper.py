import os
from datetime import datetime

import pandas as pd
import requests
from bs4 import BeautifulSoup


# ==========================
# CONFIGURATION
# ==========================

URL = "https://books.toscrape.com"


# ==========================
# DOWNLOAD PAGE
# ==========================

response = requests.get(URL)
soup = BeautifulSoup(response.text, "html.parser")

print("Website:", soup.title.text)


# ==========================
# SCRAPE PRODUCTS
# ==========================

products = soup.find_all("article")

books = []

for product in products:

    title = product.h3.a["title"]

    price = product.find(
        "p",
        class_="price_color"
    ).text

    # Keep only digits and decimal point
    price = "".join(
        c for c in price
        if c.isdigit() or c == "."
    )

    price = float(price)

    availability = product.find(
        "p",
        class_="instock availability"
    ).text.strip()

    books.append({
        "Title": title,
        "Price": price,
        "Availability": availability
    })


# ==========================
# CREATE DATAFRAME
# ==========================

df = pd.DataFrame(books)

print("\nData Preview:")
print(df.head())

print("\nData Information:")
df.info()


# ==========================
# STATISTICS
# ==========================

average_price = df["Price"].mean()
max_price = df["Price"].max()
min_price = df["Price"].min()
total_books = len(df)

print("\nStatistics")
print("-" * 30)
print(f"Total books: {total_books}")
print(f"Average price: {average_price:.2f}")
print(f"Most expensive book: {max_price:.2f}")
print(f"Cheapest book: {min_price:.2f}")


# ==========================
# CREATE DATA FOLDER
# ==========================

os.makedirs(
    "data",
    exist_ok=True
)


# ==========================
# DATE FOR FILE NAMES
# ==========================

current_datetime = datetime.now()

formatted_date = current_datetime.strftime(
    "%Y-%m-%d %H:%M:%S"
)

date_file = current_datetime.strftime(
    "%Y-%m-%d"
)


# ==========================
# EXPORT CSV & EXCEL
# ==========================

df.to_csv(
    f"data/products_{date_file}.csv",
    index=False
)

df.to_excel(
    f"data/products_{date_file}.xlsx",
    index=False
)

print("\nCSV and Excel files created successfully.")


# ==========================
# TOP 5 MOST EXPENSIVE BOOKS
# ==========================

top_books = df.sort_values(
    by="Price",
    ascending=False
).head(5)

top_books.to_csv(
    "data/top_5_books.csv",
    index=False
)

print("Top 5 books file created successfully.")


# ==========================
# REPORT GENERATION
# ==========================

report = f"""
Books Scraping Report
=====================

Generated on: {formatted_date}

Total books: {total_books}

Average price: {average_price:.2f}

Most expensive book: {max_price:.2f}

Cheapest book: {min_price:.2f}
"""

with open(
    "data/report.txt",
    "w",
    encoding="utf-8"
) as file:
    file.write(report)

print("Report generated successfully.")