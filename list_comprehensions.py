# L = []
# for n in range(12):
#     L.append(n ** 2)
# print(L)

# N =  [n ** 2 for n in range(12)]
# print(N)  


# vendor_names = ['tata electronics', 'reliance digital', 'infosys supplies']

# L = []
# for name in vendor_names:
#     L.append(name.upper())
# print(L)

# M = [name.upper() for name in vendor_names]
# print(M)

L = [n for n in range(20) if n % 2 > 0]
print(L)

M = []
for n in range(20):
    if n % 2 > 0:
        M.append(n)
print(M)