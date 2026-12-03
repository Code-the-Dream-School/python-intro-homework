import csv

try:
    with open("../data/messy_data.csv", "r") as f:
        reader = csv.DictReader(f)
        clean_rows = []
        skipped_rows = []
        for row_num, row in enumerate(reader, start=1):
            if None in row:
                skipped_rows.append(f"Row {row_num}: extra column detected - skipped")
                continue
            try:
                name = row["name"]
                category = row["category"]
                amount = float(row["amount"]) # Triggers ValueError if float fails
                clean_rows.append({"name": name, "category": category, "amount": amount})
            except ValueError as e:
                skipped_rows.append(f"Row {row_num}: ValueError - {e}")
            except KeyError as e:
                skipped_rows.append(f"Row {row_num}: KeyError - {e}")
except FileNotFoundError:
    print("Error: \"messy_data.csv\" was not found. Please check the file path and try again.")
else:
    print("=== CSV Report ===")
    print(f"Rows attempted:  {len(clean_rows) + len(skipped_rows)}")
    print(f"Rows parsed:     {len(clean_rows)}")
    print(f"Rows skipped:    {len(skipped_rows)}")
    print()
    print("Skipped rows:")
    for msg in skipped_rows:
        print(f"  {msg}")
    print()
    print("Clean data:")
    for item in clean_rows:
        print(f"  {item["name"]} | {item["category"]} | ${item["amount"]:.2f}")