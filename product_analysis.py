products = [
    {"name": "Wireless Mouse", "category": "Electronics", "price": 499,  "in_stock": True},
    {"name": "Laptop Stand",   "category": "Accessories", "price": 850,  "in_stock": False},
    {"name": "USB Hub",        "category": "Electronics", "price": 350,  "in_stock": True},
    {"name": "Smart Watch",    "category": "Wearables",   "price": 2999, "in_stock": True},
    {"name": "Earbuds",        "category": "Electronics", "price": 1299, "in_stock": True},
]

electronics_products = [product["name"] for product in products if product["category"] == "Electronics"]

products_1000 = [product["name"] for product in products if product["price"] > 1000]

products_in_stock = [product["name"] for product in products if product["in_stock"]]

average_price = sum(product["price"] for product in products) / len(products)

labels = [product["name"] for product in products]

# print(electronics_products)
# print(products_1000)
# print(products_in_stock)
print(f"Average Price: {average_price}")