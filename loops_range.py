# fruits = ["apple", "banana", "cherry"] 

# for fruit in fruits:
#     print(fruit, len(fruit))

# words = ['cat', 'window', 'defenestrate']

# for word in words[:]:  # Loop over a slice copy of the entire list.
#     if len(word) > 6:
#         words.insert(0, word)
# print(words)

# for a in range(5):
#     print(a, end=' ')

# for e in range(5, 10):
#     print(e, end=' ')

# for i in range(5, 10, 2):
#     print(i, end=' ')

# vendor_names = ['Tata Electronics', 'Reliance Digital', 'Infosys Supplies']

# # The old way — works but verbose
# for i in range(len(vendor_names)):
#     print(i, vendor_names[i])

# # The better way — enumerate() gives index and value together
# for i, vendor in enumerate(vendor_names):
#     print(i, vendor)

for n in range(2,10):
    for x in range(2, n):
        if n % x == 0:
            print(n, 'equals', x, '*', n//x)
            break
    else:
        # loop fell through without finding a factor
        print(n, 'is a prime number')   


    