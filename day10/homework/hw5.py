temp = int(input("sheiyvane temperatura(°C)"))

if temp > 30:
    print("Hot")
elif 15 <= temp <= 30:
    print("Warm")
elif 0 <= temp <= 14:
    print("Cold")
else:
    print("Freezing")