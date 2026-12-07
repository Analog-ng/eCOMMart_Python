# product1 = float(input("Enter the price of product 1: "))
# quantity1 = int(input("Enter the quantity of product 1: "))
# product2 = float(input("Enter the price of product 2: "))
# quantity2 = int(input("Enter the quantity of product 2: "))
# product3 = float(input("Enter the price of product 3: "))
# quantity3 = int(input("Enter the quantity of product 3: "))
# product4 = float(input("Enter the price of product 4: "))
# quantity4 = int(input("Enter the quantity of product 4: "))
# product5 = float(input("Enter the price of product 5: "))
# quantity5 = int(input("Enter the quantity of product 5: "))

# product1_total = product1 * quantity1
# product2_total = product2 * quantity2
# product3_total = product3 * quantity3
# product4_total = product4 * quantity4
# product5_total = product5 * quantity5

# total_amount = product1_total + product2_total + product3_total + product4_total + product5_total

# print(f"Total Amount: {total_amount}")

total_amount = 0

for i in range(1, 6):
    product_price = float(input(f"Enter the price of product {i}: "))

    product_quantity = int(input(f"Enter the quantity of product {i}: "))

    product_total = product_price * product_quantity

    print(f"Product {i} Total: {product_total}")

    total_amount += product_total

    print(f"Total Amount after product {i}: {total_amount}")