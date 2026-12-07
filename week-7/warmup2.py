import csv

with open('/Users/melaniesutton/Documents/CodeTheDream/python-intro-homework/week-7/data/students.csv', 'r') as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(row['name'], row['score'])
