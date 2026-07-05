grade = int(input("Enter your grade "))

if grade >= 90 :
    print("CONGRATS YOU GOT AN A :)")
elif grade >= 80 and grade < 89 :
    print("Good job you got a B :)")
elif grade >= 70 and grade < 79 :
    print("A little bad you got a C :(")
elif grade >= 60 and grade < 69 :
    print(" To bad you got a D :(")
else:
    print(" VERY BAD YOU GOT AN F :(")