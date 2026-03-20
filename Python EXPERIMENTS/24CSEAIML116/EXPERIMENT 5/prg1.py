a, b = 0, 1
fib = []
while a <= 1000:
    fib.append(a)
    temp = a
    a = b
    b = temp + b

sum_even = 0
for x in fib:
    if x % 2 == 0:
        sum_even += x

print("Fibonacci series:", fib)
print("Sum of even-valued terms:", sum_even)
