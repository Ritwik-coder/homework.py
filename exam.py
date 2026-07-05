score = int(input("Enter your score"))
attendance = int(input("Enter your attendance percentage"))
if score <= 50 and attendance <= 75:
    print("You have failed the course")
elif score >= 50 and attendance <= 75:
    print("You have failed the course")
elif score <= 50 and attendance >= 75:
    print("You have failed the course") 
else:
    print("You have passed the course")