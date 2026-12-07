# Shopping Bill Generator

name = "Notebook"
price = int(input("Enter first number: "))
quantity = 3

total = price * quantity
discount = 10
final_amount = total - discount

print("SHOPPING BILL")
print("Product:", name)
print("Price:", price)
print("Quantity:", quantity)
print("Total:", total)
print("Discount:", discount)
print("Final Amount:", final_amount)

