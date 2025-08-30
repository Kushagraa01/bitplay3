def swap_using_bitwise(a,b): 
     a=a^b
     b=a^b
     a=a^b
     print("The new value for a is ",a," and b is ",b)


num1=int(input("Enter the value for a :"))
num2=int(input("Enter the value for b :"))
swap_using_bitwise(num1 ,num2)