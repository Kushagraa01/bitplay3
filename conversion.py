def decimal_to_binary(n):
    return bin(n).replace("0b", "")

# Convert binary to decimal
def binary_to_decimal(b):
    return int(b, 2)
    
print(decimal_to_binary(4))   
print(binary_to_decimal("100")) 