age = int(input("What is your age"))
height = int(input("What is your height in cm"))

if age < 10 and height < 120:
    print("Sorry you can't go on the ride")
elif age < 10 and height > 120:
    print("Sorry you can't go on the ride")
elif age > 10 and height < 120:
    print("Sorry you can't go on the ride")
else:
    print("You can go on the ride") 