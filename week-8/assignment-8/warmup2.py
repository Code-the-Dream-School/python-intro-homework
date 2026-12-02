try:
    number_1 = int(input("Enter the numerator: "))
    number_2 = int(input("Enter the denominator: "))

    answer = number_1 / number_2

    print(answer)

except ZeroDivisionError:
    print("Can't divide by zero. - please try a non-zero denominator")

