age = int(input("Give me your age: "))
license = input("Do you have a driving license. yes or no: ")

if age < 18 or license == "no":
    print("Sorry you can't drive")
elif age >= 18 and license == "no":
    print("Sorry you can't drive")
else:
    print("Congrats you can drive")