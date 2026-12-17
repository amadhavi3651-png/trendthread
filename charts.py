"""Creates charts from the product data in trendthread.py. Run: python charts.py"""
import ast
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Read the product list without starting the menu program
tree = ast.parse(open("trendthread.py", encoding="utf-8").read())
products = next(ast.literal_eval(n.value) for n in tree.body
                if isinstance(n, ast.Assign) and n.targets[0].id == "products")

os.makedirs("charts", exist_ok=True)


def chart(filename, title, data, label, colors="#2F6B3C"):
    names, values = zip(*data)
    plt.figure(figsize=(10, 5.5))
    bars = plt.barh(names, values, color=colors)
    plt.bar_label(bars, fmt="{:,.0f}", padding=3)
    plt.gca().invert_yaxis()
    plt.title(title)
    plt.xlabel(label)
    plt.margins(x=0.12)
    plt.tight_layout()
    plt.savefig("charts/" + filename, dpi=150)
    plt.close()


revenue, profit = {}, {}
for p in products:
    c = p["category"]
    revenue[c] = revenue.get(c, 0) + p["sold"] * p["price"]
    profit[c] = profit.get(c, 0) + p["sold"] * (p["price"] - p["cost"])

by = lambda d: sorted(d.items(), key=lambda x: -x[1])
chart("revenue_by_category.png", "Revenue by Category", by(revenue), "Rs")
chart("profit_by_category.png", "Gross Profit by Category", by(profit), "Rs")
chart("units_sold.png", "Units Sold by Product", by({p["name"]: p["sold"] for p in products}), "Units")
stock = sorted([(p["name"], p["stock"]) for p in products], key=lambda x: x[1])
chart("stock_levels.png", "Stock Levels (red = low stock, 10 or fewer)", stock, "Units",
      ["#C0392B" if s <= 10 else "#2F6B3C" for _, s in stock])
print("Charts saved in the charts folder")
