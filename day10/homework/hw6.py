

password = "goal777"
user_password = input("sheiyvane paroli")

if user_password == password:
    print("Correct Password")
elif len(user_password) > 5:
    print("Wrong Password")
else:
    print("Password is too short")