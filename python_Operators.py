# a = [1,2,3]
# b = [1,2,3]

# print(a == b)  

# price = int(input("Enter the price: "))

# gst = 0.18 * price
# total_price = price + gst

# print(f"Price: {price}")
# print(f"GST: {gst}")
# print(f"Total Price: {total_price}")

weight = float(input("Enter the weight of the product in kg: "))

if weight <= 1:
    shipping_cost = 50
else:
    shipping_cost = 50 + (30 * (weight - 1))

print(f"Shipping Cost: {shipping_cost}")

