operator = input("enter the following arithmethic signs for calculation,+,-,/,x: ")
first_number = float(input("enter the 1st number you want to calculate with: "))
second_number = float(input("enter the 2nd number you want to calculate with: "))
if operator == "+":
    print(f"your result is {first_number + second_number} ")
elif operator == "-":
    print(f"your result is {first_number - second_number} ")
elif operator == "/":
    print(f"your result is {first_number / second_number} ")
elif operator == "x":
    print(f"your result is {first_number * second_number} ")
elif operator == " ":
    print("enter the correct format")
else:
    print("please enter the correct format , try again")
