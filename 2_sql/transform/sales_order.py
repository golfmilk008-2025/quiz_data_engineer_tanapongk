import json
import csv
import os

input_json = r"/Users/golf/Downloads/tt/data/sales_order.json"
output_csv = r"/Users/golf/Downloads/tt/csv/sales_order.csv"

os.makedirs(os.path.dirname(output_csv), exist_ok=True)

with open(input_json, "r", encoding="utf-8") as f:
    records = json.load(f)

if isinstance(records, dict):
    records = [records]

rows = []

for order in records:
    products = order.get("products", []) or []
    for p_idx, p in enumerate(products):
        items = (p or {}).get("items", []) or [None]

        for i_idx, it in enumerate(items):
            it = it or {}
            rows.append({
                # order/header
                "sourceId": order.get("sourceId"),
                "msgTime": order.get("msgTime"),
                "msgType": order.get("msgType"),
                "orderType": order.get("orderType"),
                "salesOrderId": order.get("salesOrderId"),
                "shopId": order.get("shopId"),
                "createdTime": order.get("createdTime"),
                "currencyCode": order.get("currencyCode"),

                # product line
                "lineNumber": p.get("lineNumber"),
                "productId": p.get("productId"),
                "productQuantity": p.get("quantity"),
                "grossAmount": p.get("grossAmount"),
                "referenceLineNumber": p.get("referenceLineNumber"),

                # item under product
                "itemId": it.get("itemId"),
                "itemType": it.get("type"),
                "itemQuantity": it.get("quantity"),

                # indexes (ช่วยทำ PK ได้ เช่น salesOrderId+lineNumber+__items_index)
                "__product_index": p_idx,
                "__item_index": i_idx,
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
