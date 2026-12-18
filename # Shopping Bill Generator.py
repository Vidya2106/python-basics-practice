name = "Notebook"
price = int(input("Enter price: "))
quantity = 3

total = price * quantity

discount = 10
discount_amount = (total * discount) / 100

final_amount = total - discount_amount

print("SHOPPING BILL")
print("Product:", name)
print("Price:", price)
print("Quantity:", quantity)
print("Total:", total)
print("Discount:", discount_amount)
print("Final Amount:", final_amount)

