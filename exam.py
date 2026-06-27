while True:
    print("welcome to the bill splitterapp !")
    break

amount = float(input("enter your total amount : "))    
people = int(input("enter number of people :"))
percentage = float(input("enter tip percentage (0/5/10/15/20):"))

if people <= 0:
    print("number of people cannot be zero or negative")

Tip_amount = float(input("enter tip amount :"))
total_bill = amount + Tip_amount
print(f"total bill amount: ${total_bill:.2f}")
if people <= 0:
    print("number of people cannot be zero or negative")
else:
    if percentage < 0 or percentage > 20:
        print("invalid tip percentage. please enter a value between 0 and 20.")
    else:
        total_amount = amount + Tip_amount
        amount_per_person = total_amount / people
        print(f"each person should pay: ${amount_per_person:.2f}")
        print( input("would you like to calculate another bill? (yes/no): "))
        print("thenk you for using the bill splitter app:")