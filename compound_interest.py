quit_program = False

while True:
    try:
        p_input = input("Enter the principal amount (P) or 'q' to quit: ")
        if p_input.lower() == 'q':
            quit_program = True
            break
        principal = float(p_input)
        r_input = input("Enter the annual interest rate in decimals (r) or 'q' to quit: ")
        if r_input.lower() == 'q':
            quit_program = True
            break
        rate = float(r_input)

        t_input = input("Enter the time in years (t) or 'q' to quit: ")
        if t_input.lower() == 'q':
            quit_program = True
            break
        time = float(t_input)

        n_input = input("Enter the compounding frequency per year (n) or 'q' to quit: ")
        if n_input.lower() == 'q':
            quit_program = True
            break
        n = float(n_input)

        if principal < 0:
            print("Principal amount cannot be negative. Please enter a valid amount.")
            continue
        if rate < 0:
            print("Interest rate cannot be negative. Please enter a valid rate.")
            continue
        if time < 0:
            print("Time cannot be negative. Please enter a valid time.")
            continue
        if n <= 0:
            print("The compounding frequency must be greater than zero.")
            continue

        break

    except ValueError:
        print("Invalid input. Please enter numeric values or 'q' to quit.")

if not quit_program:
    final_balance = principal * (1 + rate / n) ** (n * time)
    print(f"Final Balance:{round(final_balance, 2)}")
else:
    print("Calculator closed.")
