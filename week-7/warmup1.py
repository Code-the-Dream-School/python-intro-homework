with open('/Users/melaniesutton/Documents/CodeTheDream/python-intro-homework/week-7/data/notes.txt','r') as file:
    lines = file.readlines()

    counter = 1
    for line in lines:
        print(f"Line {counter}: {line.strip()}")
        counter = counter + 1
