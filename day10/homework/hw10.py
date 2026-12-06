

age = int(input("sheiyvane asaki "))
has_license = input("gaqvs martvis mowmoba ki/ara ")

if age >= 18 and has_license == "ki":
    print("You can drive")
elif age >= 18 and has_license == "ara":
    print("You need a license")
else:
    print("You are too young")