while True:
    username = input("Create a username: ")
    if " " in username:
        print("Username must not contain spaces.")
    elif not username.isalpha():
        print("Username must contain only letters.")
    elif len(username) < 4:
        print("Username must be at least 4 characters long.")
    elif len(username) > 15:
        print("Username must be no more than 15 characters long.")
    else:
        print(f"Username is valid. Hello, {username}")
        break
