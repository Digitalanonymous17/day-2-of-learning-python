menu = {"burger": 30, "milkshake": 25, "himenta": 5, "fries": 40, "cheeseballs": 50}
cart = []
total = 0

for key, value in menu.items():
    print(f"The items in the menu are {key} {value}$")

while True:
    shopper = input("Enter the items you want to buy (press q to quit): ").lower()
    if shopper == "q":
        break
    if shopper not in menu:
        print("enter the items mentioned in the list only")
    else:
        cart.append(shopper)
        print(cart)
        total += menu[shopper]
        print(f"Your total is {total}$")

print(f"You bought {cart} for {total}$")
