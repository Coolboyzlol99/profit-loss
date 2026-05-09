#Starting print
print("In this program we have made a code which tells you if you got a profit or loss")

#Taking prices input from user
actual_cost = float(input("Enter the actual amount of the product: "))
sale_cost = float(input("Enter the amount you sold it for: "))

#Profit or Loss
num = sale_cost - actual_cost
if num > 0:
    print("The profit is ",num,"rupees")
else:
    print("The loss is ",num,"rupees")
