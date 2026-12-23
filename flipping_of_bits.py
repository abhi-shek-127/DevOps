n = int(input("Enter a Number: "))
mask = (1 << n.bit_length()) - 1
res = n ^ mask
print(f"{n} converted to {res}")