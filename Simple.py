#Hey guys this is a simple interest calculator i made
while True:
    principal = input("Enter principal aka starting amount of money press (q to quit): ")
    if principal == "q".lower():
        print("Exiting program")
        break
    try:
        principal = int(principal)
    except ValueError:
        print("Enter digits only")
        continue

    rate = input("Enter interest rate per year (press q to quit): ")
    if rate == "q".lower():
        print("Exiting program")
        break
    try:
        rate = float(principal)
    except ValueError:
        print("Enter digits only")
        continue
    time = input("Enter how much time the interest lasts (press q to quit): ")
    if time == "q".lower():
        print("Exiting program")
        break
    try:
        time = int(time)
    except ValueError:
        print("Enter digits only")
        continue
    simple_interest = principal * rate * time
    print(f"your simple interest is {simple_interest}")
