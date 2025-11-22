def consecutive_ones(n):
    string= bin(n).replace("0b", "")
    max_consecutive_ones = 0
    current_consecutive_ones = 0
    for bit in string:
        if bit == '1':
            current_consecutive_ones += 1
        else:
            max_consecutive_ones = max(max_consecutive_ones, current_consecutive_ones)
            current_consecutive_ones = 0

    max_consecutive_ones = max(max_consecutive_ones, current_consecutive_ones)

    return max_consecutive_ones

a=int(input("Enter the number:"))
result=consecutive_ones(a)
print(result)