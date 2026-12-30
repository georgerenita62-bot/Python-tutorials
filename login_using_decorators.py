def login_required(func):
    def inner():
        username = input("Enter username: ")
        password = input("Enter password: ")

        if username == "admin" and password == "1234":
            print("Login successful!")
            func()
        else:
            print("Invalid login!")

    return inner


@login_required
def dashboard():
    print("Welcome to your dashboard!")
dashboard()