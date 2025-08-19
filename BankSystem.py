# make a transfer operation
# make a update operation change password etc


# DataBase For The Accounts
accounts = {
    "Hamza": {"password": "admin111", "balance": 1000},
}


# Sign Up Function
def sign_up():
    print("--- Sign Up ---")
    try:
        sign_name = str(input("Enter your name: "))
    except ValueError:
        print("Invalid username. Try again without number.\n")
        return sign_up()
    sign_password = input("Enter a password: ")
    try:
        nb = int(input("Enter initial balance: "))
    except ValueError:
        print("Enter numbers only\n")
        return sign_up()
    accounts[sign_name] = {"password": sign_password, "balance": nb}
    print("Account created successfully!\n")


# Accounts List Function
def accounts_list():
    print("--- Accounts List ---\n".center(35))
    print("Accounts  |  Password | Balance")
    print("-------------------------------")

    for name, info in accounts.items():
        print(f"{name:<8} | {info['password']:<10} | {info['balance']}$".center(35))


# Login Function
def login():
    print("--- Login ---")

    log_nam = str(input("Enter your name: "))

    log_pas = input("Enter your password: ")

    if log_nam in accounts:
        # Check the password
        if accounts[log_nam]["password"] == log_pas:
            print(f"\n--- Hello, {log_nam} ---".center(35))
            while True:
                print(
                    """
                --- Menu ---
                1. Deposit
                2. Withdraw
                3. Check Balance
                4. Logout
                """
                )

                choice2 = int(input("Enter choice: "))

                if choice2 == 1:
                    dep_amount = int(input("Enter amount to deposit: "))
                    accounts[log_nam]["balance"] += int(dep_amount)
                    print(
                        f"Deposit successful. New balance: {accounts[log_nam]["balance"]}$"
                    )
                elif choice2 == 2:
                    wit_amount = int(input("Enter amount to deposit: "))
                    accounts[log_nam]["balance"] -= int(wit_amount)
                    print(
                        f"Withdraw successful. New balance: {accounts[log_nam]["balance"]}$"
                    )
                elif choice2 == 3:
                    print(f" your balance is {accounts[log_nam]["balance"]}$")
                elif choice2 == 4:
                    break

        else:
            print("Wrong password. Try again.\n")
            return login()
    else:
        print(
            "Account not found. Please sign up first or make sure you wrote it right.\n"
        )
        return login()


while True:
    # Menu Section
    print(
        """
        ========== Bank System ==========
        -- [1] Sign Up.
        -- [2] Login.
        -- [3] Show Accounts List.
        -- [4] Exit.
        =================================
        """
    )

    try:
        choice = int(input("Enter choice: "))

    except ValueError:
        print("Enter number only")

    if choice == 1:
        sign_up()

    elif choice == 2:
        login()

    elif choice == 3:
        accounts_list()

    elif choice == 4:
        break
