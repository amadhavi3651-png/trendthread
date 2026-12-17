# TrendThread: Fashion Store Trend Analytics

## Introduction
TrendThread is a menu-driven Python program that helps a fashion store manage inventory and understand sales. It can add and search products, record sales, update stock, flag low stock, clean data, store data in SQLite and export CSV, JSON and text reports.

**Technologies:** Core Python, file handling, CSV, JSON, SQLite, Matplotlib (charts)

## Results (sample data, 10 products)
| Measure | Value |
|---|---|
| Total revenue | Rs 16,01,997 |
| Gross profit | Rs 8,84,637 |
| Units sold | 1,203 |
| Gross margin | 55.22% |
| Top category | Dresses |
| Best seller | Graphic T-Shirt |
| Slowest product | Puffer Jacket |

![Revenue by category](charts/revenue_by_category.png)
![Profit by category](charts/profit_by_category.png)
![Units sold](charts/units_sold.png)
![Stock levels](charts/stock_levels.png)

## How to run
    python trendthread.py
    pip install matplotlib
    python charts.py

## Limitations
The data is sample data, and saved CSV files are not loaded again when the program restarts.
