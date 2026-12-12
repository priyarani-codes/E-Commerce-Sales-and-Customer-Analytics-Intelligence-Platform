import csv

file_path = r"C:\Users\Lenovo\OneDrive\Videos\Desktop\E-Commerce-Sales-and-Customer-Analytics-Intelligence-Platform\data\clean_sales_data.csv"

with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.reader(file)
    total_rows = sum(1 for row in reader) - 1

print("Total CSV Data Rows:", total_rows)