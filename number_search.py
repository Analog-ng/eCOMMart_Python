numbers = [10, 20, 30, 40, 50]

user_input = int(input("Enter a number to search in the list: "))

for number in numbers:
    if number == user_input:
        print(f"{user_input} found in the list.")
        break
else:
    print(f"{user_input} not found in the list.")