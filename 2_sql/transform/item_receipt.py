import json
import csv

def flatten_dict(d, parent_key="", sep="."):
    out = {}
    for k, v in (d or {}).items():
        key = f"{parent_key}{sep}{k}" if parent_key else str(k)
        if isinstance(v, dict):
            out.update(flatten_dict(v, key, sep=sep))
        else:
            out[key] = v
    return out

input_json = r"/Users/golf/Downloads/tt/data/item_receipt.json"
output_csv = r"/Users/golf/Downloads/tt/csv/item_receipt.csv"

DETAIL_FIELD = "receiptDetail"   # ชื่อลิสต์ซ้อนในไฟล์นี้

with open(input_json, "r", encoding="utf-8") as f:
    records = json.load(f)

if isinstance(records, dict):
    records = [records]

rows = []
all_keys = set()

for idx, r in enumerate(records):
    if not isinstance(r, dict):
        continue

    # header (เอาทุกอย่างยกเว้น receiptDetail)
    header = dict(r)
    details = header.pop(DETAIL_FIELD, []) or []

    header_flat = flatten_dict(header)

    # ถ้าไม่มี detail ก็ยังอยากได้ 1 แถว (optional)
    if not details:
        row = {**header_flat, "__detail_index": None}
        rows.append(row)
        all_keys.update(row.keys())
        continue

    # 1 row ต่อ 1 detail
    for j, d in enumerate(details):
        detail_flat = flatten_dict(d) if isinstance(d, dict) else {"detail_value": d}
        row = {
            **header_flat,
            **{f"{DETAIL_FIELD}.{k}": v for k, v in detail_flat.items()},
            "__detail_index": j
        }
        rows.append(row)
        all_keys.update(row.keys())

# สร้าง header แบบ dynamic: ให้ __detail_index มาก่อน ที่เหลือเรียงชื่อ
fieldnames = ["__detail_index"] + sorted(k for k in all_keys if k != "__detail_index")

with open(output_csv, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
    w.writeheader()
    w.writerows(rows)

print("Done:", output_csv)
