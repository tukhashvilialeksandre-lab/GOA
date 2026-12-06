

day = input("sheiyvane kviris dge inglisurad")

if day == "Monday":
    print("Start of the week")
elif day == "Friday":
    print("Almost Weekend")
elif day == "Saturday" or day == "Sunday":
    print("Weekend")
else:
    print("Weekday")