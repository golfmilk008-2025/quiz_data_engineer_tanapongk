import json
import csv
import os

input_json = r"/Users/golf/Downloads/tt/data/item.json"
output_csv = r"/Users/golf/Downloads/tt/csv/item.csv"

os.makedirs(os.path.dirname(output_csv), exist_ok=True)

with open(input_json, "r", encoding="utf-8") as f:
    records = json.load(f)

# รองรับกรณีเป็น dict เดี่ยว
if isinstance(records, dict):
    records = [records]

if not records:
    print("No rows to write.")
else:
    fieldnames = list(records[0].keys())

    with open(output_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(records)

    print("Done:", output_csv)
