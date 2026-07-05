side1 = int(input("Enter 1 side of the triangle: "))
side2 = int(input("Enter 2 side of the triangle: "))
side3 = int(input("Enter 3 side of the triangle: "))

if side1 + side2 + side3 == 180:
    print("This is a valid triangle")
else:
    print("This is not a valid triangle")
    