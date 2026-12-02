import csv
file_path = "/Users/melaniesutton/Documents/CodeTheDream/python-intro-homework/week-8/data/messy_data.csv"

# Empty lists
valid_rows = []
errors = []

total_rows = 0

with open(file_path, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row_number, row in enumerate(reader, start=1):
            total_rows += 1

            if None in row:
                errors.append(
                    f"Row {row_number}: extra column detected — skipped"
                )
                continue


            # Try opening CSV file
            try:
                name = row["name"]
                category = row["category"]
                amount = float(row["amount"])

                # Check for missing values
                if not name or not category:
                    raise ValueError("missing name or category")

                valid_rows.append({
                    "name": name,
                    "category": category,
                    "amount": amount
                            })

            # Handle invalid data
            except ValueError as e:
                    errors.append(
                        f"Row {row_number}: ValueError - {e}"
                            )

            except KeyError as e:
                    errors.append(
                            f"Row {row_number}: KeyError - Missing column {e}"
                            )

            except FileNotFoundError as e:
                print(f"Could not read file: {e}")     

        

            # Print final report
            print("\n=== CSV Report ===")

            print("Rows attempted:", total_rows)
            print("Rows parsed:", len(valid_rows))
            print("Rows skipped:", len(errors))

            print("\nSkipped rows:")

            for error in errors:
                print(error)

            print("\nClean data:")

            for row in valid_rows:
                print(
                    f"{row['name']} | {row['category']} | "
                    f"${row['amount']:.2f}"
                )
