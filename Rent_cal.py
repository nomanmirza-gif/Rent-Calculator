# The input we need
# 1. The monthly rent 
# 2. the numer of persons
# 3. the payment of food we order whole month
# 4. electricity bill
# 5. water bill
#6. Internet bill


monthly_rent = int(input("Enter the monthly rent: "))
number_of_persons = int(input("Enter the number of persons: "))
food_payment = int(input("Enter the payment of food for the whole month: "))
electricity_bill = int(input("Enter the electricity bill: "))
water_bill = int(input("Enter the water bill: "))
internet_bill = int(input("Enter the internet bill: "))
charge_unit = int(input("Enter the charge unit here: "))

total_bill = electricity_bill * charge_unit

output = (monthly_rent + food_payment + total_bill + water_bill + internet_bill) / number_of_persons
print("The amount each person has to pay is: ", output)  