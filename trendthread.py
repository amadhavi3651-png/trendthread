import csv
import json
import sqlite3
import os
from datetime import datetime

# ==========================================
# TRENDTHREAD - FASHION STORE TREND ANALYTICS
# ==========================================

PRODUCT_FILE = "products.csv"
SALES_FILE = "sales.csv"
DATABASE_FILE = "trendthread.db"

# ==========================================
# 1. SAMPLE DATASET
# ==========================================

products = [
    {"sku": "SKU001", "name": "Classic White Shirt", "category": "Shirts",
     "size": "M", "colour": "White", "stock": 35, "price": 899, "cost": 420, "sold": 120},

    {"sku": "SKU002", "name": "Linen Blue Shirt", "category": "Shirts",
     "size": "L", "colour": "Blue", "stock": 42, "price": 1299, "cost": 610, "sold": 95},

    {"sku": "SKU003", "name": "Graphic T-Shirt", "category": "T-Shirts",
     "size": "M", "colour": "Black", "stock": 60, "price": 699, "cost": 260, "sold": 210},

    {"sku": "SKU004", "name": "Pink T-Shirt", "category": "T-Shirts",
     "size": "S", "colour": "Pink", "stock": 9, "price": 599, "cost": 220, "sold": 155},

    {"sku": "SKU005", "name": "Straight Fit Jeans", "category": "Jeans",
     "size": "M", "colour": "Blue", "stock": 22, "price": 1799, "cost": 850, "sold": 130},

    {"sku": "SKU006", "name": "Wide Leg Jeans", "category": "Jeans",
     "size": "L", "colour": "Blue", "stock": 4, "price": 1999, "cost": 940, "sold": 75},

    {"sku": "SKU007", "name": "Floral Summer Dress", "category": "Dresses",
     "size": "S", "colour": "Floral", "stock": 5, "price": 1599, "cost": 700, "sold": 180},

    {"sku": "SKU008", "name": "Black Midi Dress", "category": "Dresses",
     "size": "M", "colour": "Black", "stock": 25, "price": 1899, "cost": 820, "sold": 88},

    {"sku": "SKU009", "name": "Hooded Sweatshirt", "category": "Sweatshirts",
     "size": "M", "colour": "Grey", "stock": 48, "price": 1499, "cost": 680, "sold": 105},

    {"sku": "SKU010", "name": "Puffer Jacket", "category": "Jackets",
     "size": "L", "colour": "Olive", "stock": 2, "price": 2999, "cost": 1550, "sold": 45}
]

sales = []


# ==========================================
# 2. PRODUCT CLASS
# ==========================================

class Product:

    def __init__(self, sku, name, category, size, colour,
                 stock, price, cost, sold=0):

        self.sku = sku
        self.name = name
        self.category = category
        self.size = size
        self.colour = colour
        self.stock = stock
        self.price = price
        self.cost = cost
        self.sold = sold

    def calculate_profit(self):

        return (self.price - self.cost) * self.sold

    def update_stock(self, quantity):

        self.stock += quantity

        if self.stock < 0:
            self.stock = 0


# ==========================================
# 3. SAVE DATA
# ==========================================

def save_products():

    with open(PRODUCT_FILE, "w", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=products[0].keys()
        )

        writer.writeheader()
        writer.writerows(products)


def save_sales():

    if not sales:
        return

    with open(SALES_FILE, "w", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=sales[0].keys()
        )

        writer.writeheader()
        writer.writerows(sales)


# ==========================================
# 4. ADD NEW PRODUCT
# ==========================================

def add_product():

    print("\nADD NEW PRODUCT")

    sku = input("Enter SKU: ")

    for product in products:

        if product["sku"] == sku:
            print("Product already exists!")
            return

    name = input("Enter product name: ")
    category = input("Enter category: ")
    size = input("Enter size: ")
    colour = input("Enter colour: ")

    try:

        stock = int(input("Enter stock quantity: "))
        price = float(input("Enter selling price: "))
        cost = float(input("Enter cost price: "))

        if stock < 0 or price <= 0 or cost < 0:
            print("Invalid stock or price.")
            return

    except ValueError:

        print("Please enter valid numbers.")
        return

    new_product = {
        "sku": sku,
        "name": name,
        "category": category,
        "size": size,
        "colour": colour,
        "stock": stock,
        "price": price,
        "cost": cost,
        "sold": 0
    }

    products.append(new_product)

    save_products()

    print("Product added successfully!")


# ==========================================
# 5. VIEW ALL PRODUCTS
# ==========================================

def view_products():

    print("\n========== PRODUCT INVENTORY ==========")

    for p in products:

        print("--------------------------------")
        print("SKU:", p["sku"])
        print("Product:", p["name"])
        print("Category:", p["category"])
        print("Size:", p["size"])
        print("Colour:", p["colour"])
        print("Stock:", p["stock"])
        print("Selling Price: Rs.", p["price"])
        print("Units Sold:", p["sold"])


# ==========================================
# 6. RECORD SALES
# ==========================================

def record_sale():

    sku = input("\nEnter product SKU: ")

    for p in products:

        if p["sku"] == sku:

            try:

                quantity = int(input("Enter quantity sold: "))

                if quantity <= 0:
                    print("Quantity must be positive.")
                    return

                if quantity > p["stock"]:
                    print("Insufficient stock!")
                    return

            except ValueError:

                print("Invalid quantity.")
                return

            revenue = quantity * p["price"]

            profit = quantity * (p["price"] - p["cost"])

            p["stock"] -= quantity
            p["sold"] += quantity

            sale = {
                "sale_id": len(sales) + 1,
                "date": datetime.now().strftime("%Y-%m-%d"),
                "sku": sku,
                "product": p["name"],
                "quantity": quantity,
                "revenue": revenue,
                "profit": profit
            }

            sales.append(sale)

            save_products()
            save_sales()

            print("\nSale recorded successfully!")
            print("Revenue: Rs.", revenue)
            print("Profit: Rs.", profit)

            return

    print("Product not found!")


# ==========================================
# 7. SEARCH PRODUCT
# ==========================================

def search_product():

    keyword = input("\nEnter product name or category: ").lower()

    found = False

    for p in products:

        if (keyword in p["name"].lower()
                or keyword in p["category"].lower()
                or keyword in p["sku"].lower()):

            print("\nProduct:", p["name"])
            print("SKU:", p["sku"])
            print("Category:", p["category"])
            print("Stock:", p["stock"])
            print("Price:", p["price"])

            found = True

    if not found:
        print("No product found!")


# ==========================================
# 8. UPDATE STOCK
# ==========================================

def update_stock():

    sku = input("\nEnter SKU: ")

    for p in products:

        if p["sku"] == sku:

            try:

                quantity = int(input("Enter stock quantity to add: "))

                if quantity < 0:
                    print("Enter a positive quantity.")
                    return

                p["stock"] += quantity

                save_products()

                print("Stock updated successfully!")
                print("New Stock:", p["stock"])

            except ValueError:

                print("Invalid quantity.")

            return

    print("Product not found!")


# ==========================================
# 9. LOW STOCK ANALYSIS
# ==========================================

def low_stock_analysis():

    print("\n========== LOW STOCK PRODUCTS ==========")

    found = False

    for p in products:

        if p["stock"] <= 10:

            print(p["name"], "- Stock:", p["stock"])

            found = True

    if not found:
        print("No low-stock products.")


# ==========================================
# 10. SALES ANALYSIS
# ==========================================

def sales_analysis():

    total_revenue = 0
    total_profit = 0
    total_units = 0

    category_sales = {}

    for p in products:

        revenue = p["sold"] * p["price"]

        profit = p["sold"] * (p["price"] - p["cost"])

        total_revenue += revenue
        total_profit += profit
        total_units += p["sold"]

        category = p["category"]

        category_sales[category] = (
            category_sales.get(category, 0) + revenue
        )

    print("\n========== SALES ANALYSIS ==========")

    print("Total Revenue: Rs.", total_revenue)
    print("Total Gross Profit: Rs.", total_profit)
    print("Total Units Sold:", total_units)

    if total_revenue > 0:

        margin = (total_profit / total_revenue) * 100

    else:

        margin = 0

    print("Gross Profit Margin:", round(margin, 2), "%")

    print("\nREVENUE BY CATEGORY")

    for category, revenue in category_sales.items():

        print(category, ": Rs.", revenue)

    if category_sales:

        top_category = max(
            category_sales,
            key=category_sales.get
        )

        print("\nTop Performing Category:", top_category)

    top_product = max(products, key=lambda x: x["sold"])

    print("Best Selling Product:", top_product["name"])

    slow_product = min(products, key=lambda x: x["sold"])

    print("Slow Moving Product:", slow_product["name"])


# ==========================================
# 11. DATA CLEANING
# ==========================================

def clean_data():

    print("\n========== DATA CLEANING ==========")

    seen_skus = set()
    cleaned_products = []

    for p in products:

        if p["sku"] in seen_skus:
            print("Duplicate SKU removed:", p["sku"])
            continue

        seen_skus.add(p["sku"])

        p["name"] = str(p["name"]).strip()
        p["category"] = str(p["category"]).strip().title()
        p["colour"] = str(p["colour"]).strip().title()

        if p["stock"] < 0:
            p["stock"] = 0

        if p["price"] <= 0:
            print("Invalid price:", p["name"])

        cleaned_products.append(p)

    products.clear()
    products.extend(cleaned_products)

    save_products()

    print("Data cleaning completed successfully!")


# ==========================================
# 12. SQLITE DATABASE
# ==========================================

def create_database():

    connection = sqlite3.connect(DATABASE_FILE)

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Products (
            sku TEXT PRIMARY KEY,
            name TEXT,
            category TEXT,
            size TEXT,
            colour TEXT,
            stock INTEGER,
            price REAL,
            cost REAL,
            sold INTEGER
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Sales (
            sale_id INTEGER PRIMARY KEY,
            date TEXT,
            sku TEXT,
            product TEXT,
            quantity INTEGER,
            revenue REAL,
            profit REAL
        )
    """)

    cursor.execute("DELETE FROM Products")
    cursor.execute("DELETE FROM Sales")

    for p in products:

        cursor.execute("""
            INSERT INTO Products VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            p["sku"], p["name"], p["category"],
            p["size"], p["colour"], p["stock"],
            p["price"], p["cost"], p["sold"]
        ))

    for s in sales:

        cursor.execute("""
            INSERT INTO Sales VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            s["sale_id"], s["date"], s["sku"],
            s["product"], s["quantity"],
            s["revenue"], s["profit"]
        ))

    connection.commit()

    print("\nDatabase created successfully!")

    print("\nLOW STOCK PRODUCTS FROM DATABASE")

    cursor.execute("""
        SELECT name, stock
        FROM Products
        WHERE stock <= 10
        ORDER BY stock
    """)

    for row in cursor.fetchall():

        print(row)

    connection.close()


# ==========================================
# 13. EXPORT JSON REPORT
# ==========================================

def export_json():

    with open("trendthread_report.json", "w") as file:

        json.dump(products, file, indent=4)

    print("JSON report exported successfully!")


# ==========================================
# 14. BUSINESS REPORT
# ==========================================

def business_report():

    total_revenue = sum(
        p["sold"] * p["price"] for p in products
    )

    total_profit = sum(
        p["sold"] * (p["price"] - p["cost"])
        for p in products
    )

    total_units = sum(p["sold"] for p in products)

    report = []

    report.append("TRENDTHREAD BUSINESS REPORT")
    report.append("===========================")
    report.append("Total Revenue: Rs. " + str(total_revenue))
    report.append("Total Profit: Rs. " + str(total_profit))
    report.append("Total Units Sold: " + str(total_units))

    report.append("")
    report.append("PRODUCT PERFORMANCE")

    for p in products:

        report.append(
            p["name"] + " - Units Sold: " + str(p["sold"])
        )

    report.append("")
    report.append("RECOMMENDATIONS")
    report.append("1. Refill products with low stock.")
    report.append("2. Focus on best-selling products.")
    report.append("3. Review slow-moving products.")
    report.append("4. Maintain sufficient inventory.")
    report.append("5. Monitor profit margins.")

    with open("business_report.txt", "w") as file:

        file.write("\n".join(report))

    print("\nBusiness report created successfully!")

    for line in report:
        print(line)


# ==========================================
# 15. MAIN MENU
# ==========================================

def main():

    while True:

        print("\n")
        print("========================================")
        print(" TRENDTHREAD - FASHION STORE ANALYTICS")
        print("========================================")

        print("1. Add New Product")
        print("2. View All Products")
        print("3. Record Sale")
        print("4. Search Product")
        print("5. Update Stock")
        print("6. Low Stock Analysis")
        print("7. Sales Analysis")
        print("8. Data Cleaning")
        print("9. Create SQLite Database")
        print("10. Export JSON Report")
        print("11. Generate Business Report")
        print("12. Exit")

        choice = input("\nEnter your choice (1-12): ")

        if choice == "1":
            add_product()

        elif choice == "2":
            view_products()

        elif choice == "3":
            record_sale()

        elif choice == "4":
            search_product()

        elif choice == "5":
            update_stock()

        elif choice == "6":
            low_stock_analysis()

        elif choice == "7":
            sales_analysis()

        elif choice == "8":
            clean_data()

        elif choice == "9":
            create_database()

        elif choice == "10":
            export_json()

        elif choice == "11":
            business_report()

        elif choice == "12":

            save_products()
            save_sales()

            print("\nThank you for using TrendThread!")
            break

        else:

            print("Invalid choice. Please try again.")


# ==========================================
# START PROJECT
# ==========================================

print("TRENDTHREAD PROJECT STARTED")
print("Total Products Loaded:", len(products))

main()