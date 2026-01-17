import json
import csv
import os

input_json = r"/Users/golf/Downloads/tt/data/promotion.json"
output_csv = r"/Users/golf/Downloads/tt/csv/promotion.csv"

os.makedirs(os.path.dirname(output_csv), exist_ok=True)

with open(input_json, "r", encoding="utf-8") as f:
    records = json.load(f)

if isinstance(records, dict):
    records = [records]

rows = []

for promo in records:
    products = promo.get("products", []) or [None]

    for idx, sku in enumerate(products):
        rows.append({
            "sourceId": promo.get("sourceId"),
            "msgTime": promo.get("msgTime"),
            "msgType": promo.get("msgType"),
            "promotionId": promo.get("promotionId"),
            "promotionName": promo.get("promotionName"),
            "startTime": promo.get("startTime"),
            "endTime": promo.get("endTime"),
            "productSku": sku,          # แตกจาก products[]
            "__product_index": idx
        })

if not rows:
    print("No rows to write.")
else:
    fieldnames = list(rows[0].keys())

    with open(output_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)

    print("Done:", output_csv)
