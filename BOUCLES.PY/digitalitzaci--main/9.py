num1 = 15
num2 = 9
num3 = 12

if num1 >= num2 and num1 >= num3:
    max = num1
elif num2 >= num1 and num2 >= num3:
    max = num2
else:
    max = num3

print("El nombre més gran és:", max)