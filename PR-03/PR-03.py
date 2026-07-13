print("Welcome To The Bill splitter App !")

print()
Enter_bill_amount = float(input("Enter_bill_amount :"))
Enter_number_of_people = int(input("Enter_number_of_people  : "))
Enter_tip_percentage = int(input("Enter_tip_percentage:"))
print()
tip_amount = (Enter_bill_amount * Enter_tip_percentage) / 100
total_bill = Enter_bill_amount + tip_amount
per_person = total_bill / Enter_number_of_people


print("Tip Amount :" , tip_amount)
print("Total Bill with tip :" , total_bill)
print("Each person should pay :" , per_person)

print()
print("Thank You For Useing Bill splitter app")
