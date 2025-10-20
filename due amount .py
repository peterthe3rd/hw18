bill=7000
paid=int(input("Enter the paid amount: "))
due=bill-paid   
print("The due amount is:",due)
if paid>bill:
    print ("You have paid extra amount of:",paid-bill)
elif paid==bill:
    print("You have paid the exact amount.")