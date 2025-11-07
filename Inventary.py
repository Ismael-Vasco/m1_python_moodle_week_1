# data entry
# task 2
name = input("Type the product name: ")
while True:
    try:
        price = float(input("Type the price: "))
        break
    except:
        print("Please trype the correct values")

while True:   
    try:
        quantity = int(input("Type the quantity: "))
        break
    except:
        print("Please trype the correct values")

# Calculating of total cost
# task 3
total_cost = price * quantity

# format print 
# task 4
print()
print("-" * 51)
print("*" * 19, "Description", "*" * 19)
print("-" * 51)
print(f"\n Product: {name} \n price: {price} \n quantity: {quantity}")

# task 5
# this program calculate a cost base on several input such as price and quantity