print("Welcome to the tip calculator!")

bill = float(input("What was the total bill? $"))
tip = int(input("What percentage tip would you like to give? 10, 12, 15? "))
people = int(input("How many people to split the bill? "))

# Calculate the tip amount
tip_as_percent = tip / 100
total_bill = bill + (bill * tip_as_percent)

# Divide the bill among people
bill_per_person = total_bill / people

# Format to 2 decimal places
final_amount = "{:.2f}".format(bill_per_person)

print(f"Each person should pay: ${final_amount}")


