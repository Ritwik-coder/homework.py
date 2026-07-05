amount = int(input("Enter the order amount "))
membership = str(input("Do you have the  membership yes or no "))

if amount > 50 and membership == "yes" :
    print("You have free shipping for you")
elif amount > 50 and membership == "no" :
    print("We negotiated free shipping for you")
elif amount < 50 and membership == "yes" :
    print("You have free shipping")
else:
    print("You have to pay for shipping")