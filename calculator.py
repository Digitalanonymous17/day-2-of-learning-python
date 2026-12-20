while True:

    operator = input("enter the following arithmethic signs for calculation +,-,/,x (press q to quit): ")
    if operator == "q":
     print("exiting program")
     break
    elif operator not in ('+', '-', '/', 'x'):
        print("Enter the arithmethic signs accoording to the following: ")
        continue


     
    first_number = input("enter the 1st number you want to calculate with (press q to quit): ").lower()
    if first_number == "q":
       print("exiting program")
       break 
    try:
       first_number = float(first_number)
    except ValueError:
        print("Enter the correct format")
        continue
    second_number = input("enter the 2nd number you want to calculate with (press q to quit):").lower()
    if second_number == "q":
     print("exiting program")
     break
    try:
      second_number = float(second_number)
    except ValueError:
     print("Please enter numerical values only")

     continue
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
