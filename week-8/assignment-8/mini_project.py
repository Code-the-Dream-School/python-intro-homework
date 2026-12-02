import csv

parsed_rows = []
skipped_rows = []
rows_attempted = 0

try:
    with open("../data/messy_data.csv", "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row_number, row in enumerate(reader, start=1):
            rows_attempted += 1

            # Check for extra columns
            if None in row:
                skipped_rows.append(
                    f"Row {row_number}: extra column detected - skipped"
                )
                continue

            try:
                name = row["name"]
                category = row["category"]
                amount = float(row["amount"])

                parsed_rows.append({
                    "name": name,
                    "category": category,
                    "amount": amount
                })

            except ValueError as error:
                skipped_rows.append(
                    f"Row {row_number}: ValueError - {error}"
                )

            except KeyError as error:
                skipped_rows.append(
                    f"Row {row_number}: KeyError - missing column {error}"
                )

except FileNotFoundError:
    print("Error: messy_data.csv was not found. Check the file path.")
else:
    print("=== CSV Report ===")
    print(f"Rows attempted: {rows_attempted}")
    print(f"Rows parsed: {len(parsed_rows)}")
    print(f"Rows skipped: {len(skipped_rows)}")

    print("\nSkipped rows:")
    for skipped in skipped_rows:
        print(f"  {skipped}")

    print("\nClean data:")
    for row in parsed_rows:
        print(
            f"  {row['name']} | {row['category']} | ${row['amount']:.2f}"
        )
