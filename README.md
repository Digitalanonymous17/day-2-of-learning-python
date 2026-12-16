# day-2-of-learning-python
hello guys these are the projects i made today with python as a beginner


CALCULATOR SCRIPT IN PYTHON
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
WEIGHT CONVERTER IN PYTHON
weight = float(input("enter your weight: "))
unit = input("is your weight is in pounds or kilograms?: ")
if unit == "K":
    print(f"your weight in pounds is {round(weight * 2.205, 2)}")
elif unit == "k":
    print(f"your weight in pounds is {round(weight * 2.205, 2)}")
elif unit == "kg":
    print(f"your weight in pounds is {round(weight * 2.205, 2)}")
elif unit == "Kg":
    print(f"your weight in pounds is {round(weight * 2.205, 2)}")
elif unit == "KG":
    print(f"your weight in pounds is {round(weight * 2.205, 2)}")
elif unit == "kilo":
    print(f"your weight in pounds is {round(weight * 2.205, 2)}")
elif unit == "kilos":
    print(f"your weight in pounds is {round(weight * 2.205, 2)}")
elif unit == "Kilo":
    print(f"your weight in pounds is {round(weight * 2.205, 2)}")
elif unit == "Kilos":
    print(f"your weight in pounds is {round(weight * 2.205, 2)}")
elif unit == "KILO":
    print(f"your weight in pounds is {round(weight * 2.205, 2)}")
elif unit == "KILOS":
    print(f"your weight in pounds is {round(weight * 2.205, 2)}")
elif unit == "KIlo":
    print(f"your weight in pounds is {round(weight * 2.205, 2)}")
elif unit == "kilograms":
    print(f"your weight in pounds is {round(weight * 2.205, 2)}")
elif unit == "Kilograms":
    print(f"your weight in pounds is {round(weight * 2.205, 2)}")
elif unit == "kilogram":
    print(f"your weight in pounds is {round(weight * 2.205, 2)}")
elif unit == "Kilogram":
    print(f"your weight in pounds is {round(weight * 2.205, 2)}")
elif unit == "L":
    print(f"your weight in kg is {round(weight / 2.205, 2)}")
elif unit == "l":
    print(f"your weight in kg is {round(weight / 2.205, 2)}")
elif unit == "lbs":
    print(f"your weight in kg is {round(weight / 2.205, 2)}")
elif unit == "Lbs":
    print(f"your weight in kg is {round(weight / 2.205, 2)}")
elif unit == "LBS":
    print(f"your weight in kg is {round(weight / 2.205, 2)}")
elif unit == "pound":
    print(f"your weight in kg is {round(weight / 2.205, 2)}")
elif unit == "Pounds":
    print(f"your weight in kg is {round(weight / 2.205, 2)}")
elif unit == "pounds":
    print(f"your weight in kg is {round(weight / 2.205, 2)}")
elif unit == "POUND":
    print(f"your weight in kg is {round(weight / 2.205, 2)}")
elif unit == "POUNDS":
    print(f"your weight in kg is {round(weight / 2.205, 2)}")
else:
    print("Please enter correctly according to the instructions")
