import json
import csv
import os

input_json = r"/Users/golf/Downloads/tt/data/daily_usd_exchange_rate.json"
output_csv = r"/Users/golf/Downloads/tt/csv/daily_fx_rate.csv"

os.makedirs(os.path.dirname(output_csv), exist_ok=True)

with open(input_json, "r", encoding="utf-8") as f:
    records = json.load(f)

if isinstance(records, dict):
    records = [records]

rows = []

for r in records:
    rate_date = r.get("date")
    for ccy, rate in (r.get("rates") or {}).items():
        rows.append({
            "sourceId": r.get("sourceId"),
            "msgTime": r.get("msgTime"),
            "msgType": r.get("msgType"),
            "date": rate_date,
            "currencyCode": ccy,
            "per_usd_rate": rate
        })

fieldnames = list(rows[0].keys())

with open(output_csv, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=fieldnames)
    w.writeheader()
    w.writerows(rows)

print("Done:", output_csv)
