import json
import csv
import os

input_json = r"/Users/golf/Downloads/tt/data/shop.json"
output_csv = r"/Users/golf/Downloads/tt/csv/shop.csv"

os.makedirs(os.path.dirname(output_csv), exist_ok=True)

with open(input_json, "r", encoding="utf-8") as f:
    record = json.load(f)

# ถ้าเป็น dict เดี่ยว แปลงเป็น list เพื่อเขียน CSV
rows = [record]

fieldnames = list(rows[0].keys())

with open(output_csv, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

print("Done:", output_csv)
