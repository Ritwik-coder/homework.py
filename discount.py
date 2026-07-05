amount = int(input("Enter a  amount between 50-1000 "))

if amount < 100 :
    print("You have no discount , your total amount is" , amount)
elif amount >= 100 and amount < 199 :
    print("You have 10% discount , your total amount is" , amount - (amount * 0.10))
elif amount >= 200 :
    print("You have 20% discount , your total amount is" , amount - (amount * 0.20))